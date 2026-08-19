"""进程 · Actor 基础

集中调度中心单点更新状态，彻底避免共享计数器竞争。

学习目标
  1. 能解释为什么调度中心更新 total_interviews 不用加锁：
     "锁"在这里被什么替代了（只有单点在改状态）
  2. 能说出为什么退出条件用"收到恰好 total_workers 个 END"，
     而不能用"注册数 == 离场数"（B 未及注册 A 先离场会假归零）
  3. 能解释本地 batch_size 批处理削的是什么开销：逐条上报 1000 个
     候选人要通信几次，攒满再上报要几次
  4. 能对比 03_shared_value.py：同样是"多进程累加一个总数"，
     一个靠锁，一个靠集中，各适合什么场景
"""

import time
from multiprocessing import Process, Queue

END_SIGNAL = "END"  # 结束信号（Poison Pill）：本考察进程处理完了
REGISTER_SIGNAL = "REGISTER"  # 注册信号：worker 启动后报到


# Actor（调度中心）：集中状态更新的单点进程
# 所有计数都发生在调度中心这一个进程里，因此无需任何锁
#   退出条件：收到「恰好 total_workers 个」END 信号
#   不能用「注册数-离场数==0」判断：B 未及注册 A 先离场会假归零导致提前结束
def dispatch_center(task_queue: Queue, result_queue: Queue, total_workers: int):
    total_interviews = 0
    ended_workers = 0

    while True:
        msg = task_queue.get()  # 阻塞等待消息

        if msg == REGISTER_SIGNAL:
            print(f"[调度中心] 收到一个考察进程的报到（共需 {total_workers} 个）")
        elif msg == END_SIGNAL:
            ended_workers += 1
            if ended_workers == total_workers:
                break  # 预定数量的考察进程全部离场，统计结束
        else:
            # 无需加锁：只有调度中心一个进程在更新 total_interviews
            total_interviews += msg

    result_queue.put(total_interviews)


# Worker（考察进程）：处理候选人 + 本地批处理
def interviewer_process(task_queue: Queue, candidate_count: int, batch_size: int = 1000):
    task_queue.put(REGISTER_SIGNAL)  # 先向调度中心报到

    local_count = 0
    for _ in range(candidate_count):
        local_count += 1

        # 本地攒满 batch_size 再一次性上报，削减 IPC 开销：
        # 逐条上报 1000 个候选人要通信 1000 次，批处理只要 1 次
        if local_count >= batch_size:
            task_queue.put(local_count)
            local_count = 0

    # 上交剩余的本地计数
    if local_count > 0:
        task_queue.put(local_count)

    task_queue.put(END_SIGNAL)


# ==========================================
# 3. 主程序入口（HR 主进程）
# ==========================================
if __name__ == "__main__":
    CANDIDATES_PER_WORKER = 100_000
    WORKER_COUNT = 5
    EXPECTED_TOTAL = CANDIDATES_PER_WORKER * WORKER_COUNT

    task_queue = Queue()
    result_queue = Queue()

    # 启动调度中心进程（需要知道预定 worker 总数，用于判断何时收工）
    center = Process(target=dispatch_center, args=(task_queue, result_queue, WORKER_COUNT))
    center.start()

    start_time = time.perf_counter()

    # 启动考察进程
    workers = [
        Process(target=interviewer_process, args=(task_queue, CANDIDATES_PER_WORKER))
        for _ in range(WORKER_COUNT)
    ]

    for w in workers:
        w.start()
    for w in workers:
        w.join()

    # 等调度中心汇总完毕
    center.join()
    final_count = result_queue.get()

    elapsed = time.perf_counter() - start_time
    print(f"预期面试总数 : {EXPECTED_TOTAL}")
    print(f"调度中心统计 : {final_count}")
    print(f"总耗时       : {elapsed:.4f} 秒")

    print(
        "\n要点: 用 Actor 模式集中状态更新，就完全避免了「多个 worker 竞争写一个共享计数器」的问题"
    )
    print("代价是消息传递 + 批处理带来的额外通信，用 batch_size 可显著摊薄")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——"调度中心统计"和"预期面试总数"相等吗？
#    会打印几行"收到一个考察进程的报到"？对照上面的输出核对。
# Q2（破坏）：把 L48 的 `batch_size: int = 1000` 改成 `batch_size: int = 100` 再跑：
#    "总耗时"约变成原来的几倍（对照上面）？"调度中心统计"变了吗？
#    这说明 batch_size 影响的是什么、不影响的是什么？
# Q3（连接）：本文件的 worker 都很"乖"。如果考察进程-2 处理到一半崩溃了，
#    调度中心会永远等不到它的 END——10_actor_robust.py 给出容错方案。
