"""进程 · Actor 容错

worker 崩溃前向调度中心报丧，系统可恢复而非直接崩掉。

学习目标
  1. 能说出本文件的"三层监控"分别是什么：应用层 try/except 报丧、
     调度中心收 CRASH_SIGNAL、主进程轮询 is_alive/exitcode 兜底，
     各层分别抓住什么（普通异常 / 报丧消息 / kill -9 硬崩溃）
  2. 能解释为什么主进程还要 is_alive 轮询：try/except 抓不住什么
     （kill -9、段错误、OOM killer 直接杀进程，没机会执行报丧代码）
  3. 能解释调度中心 `task_queue.get(timeout=0.5)` 为什么要带超时：
     不带超时在什么情况下会死等（所有 worker 已退场但 stop_event 未置位）
  4. 能读懂最后的汇总输出，并预判去掉"模拟崩溃"（改 L42 条件）后
     status 与 crashed_workers 会变成什么
"""

import os
import time
from multiprocessing import Event, Process, Queue

# multiprocessing.Event 其实是个"工厂函数"（调用它才造出事件对象），不是类，
# 所以只能写 Event() 造对象、不能拿它当类型标注。真正的类在 synchronize 里
from multiprocessing.synchronize import Event as EventType

# 消息统一编码为 (类型, worker_id, 载荷)，Actor 只需解析一次
REGISTER_SIGNAL = "REGISTER"
COUNT_SIGNAL = "COUNT"
END_SIGNAL = "WORKER_DONE"
CRASH_SIGNAL = "WORKER_CRASHED"


# 健壮的 Worker：带全局异常捕获，应用层异常崩溃前先向 Actor 报丧
def interviewer_process(
    task_queue: Queue, candidate_count: int, worker_id: int, batch_size: int = 1000
):
    try:
        task_queue.put((REGISTER_SIGNAL, worker_id, os.getpid()))
        local_count = 0

        for i in range(candidate_count):
            # 模拟 2 号考察进程处理到一半突发故障（如 OOM）
            if worker_id == 2 and i == 15_000:
                raise RuntimeError(f"考察进程-{worker_id} 模拟出现严重故障 (例如 OOM)！")

            local_count += 1
            if local_count >= batch_size:
                task_queue.put((COUNT_SIGNAL, worker_id, local_count))
                local_count = 0

        # 剩余部分上交
        if local_count > 0:
            task_queue.put((COUNT_SIGNAL, worker_id, local_count))

        # 正常完成
        task_queue.put((END_SIGNAL, worker_id, None))

    except Exception as e:
        # 【关键点 1】捕获应用层异常，崩溃前向 Actor 报丧（带 PID 和原因）
        error_msg = f"考察进程-{worker_id} (PID: {os.getpid()}) 崩溃原因: {e}"
        task_queue.put((CRASH_SIGNAL, worker_id, error_msg))


# 具备容错监控的 Actor（调度中心）
def dispatch_center(task_queue: Queue, result_queue: Queue, stop_event: EventType):
    total_count = 0
    active_workers = {}  # {worker_id: pid}
    crashed_workers = []

    while not (stop_event.is_set() and task_queue.empty()):
        try:
            # 【关键点 2】get 带超时，避免极端情况下死等
            msg_type, worker_id, payload = task_queue.get(timeout=0.5)

            if msg_type == REGISTER_SIGNAL:
                active_workers[worker_id] = payload
                print(f"[调度中心监控] 考察进程-{worker_id} 就位 (PID: {payload})")

            elif msg_type == COUNT_SIGNAL:
                total_count += payload

            elif msg_type == END_SIGNAL:
                print(f"[调度中心监控] 考察进程-{worker_id} 正常完成")
                active_workers.pop(worker_id, None)

            elif msg_type == CRASH_SIGNAL:
                # 【关键点 3】收到崩溃报告，记录并清理
                print(f"[调度中心警报] 收到崩溃通知: {payload}")
                active_workers.pop(worker_id, None)
                crashed_workers.append(worker_id)

        except Exception:
            # get 超时，空转一次回到循环顶部复查退出条件
            pass

    result_queue.put(
        {
            "total_count": total_count,
            "crashed_workers": crashed_workers,
            "status": "SUCCESS" if not crashed_workers else "PARTIAL_FAILURE",
        }
    )


if __name__ == "__main__":
    CANDIDATE_COUNT_PER_WORKER = 30_000
    WORKER_COUNT = 4

    task_queue = Queue()
    result_queue = Queue()
    stop_event = Event()  # 主进程通知 Actor 收尾的信号

    # 启动调度中心
    center = Process(target=dispatch_center, args=(task_queue, result_queue, stop_event))
    center.start()

    # 启动考察进程
    workers = {}
    for w_id in range(1, WORKER_COUNT + 1):
        p = Process(target=interviewer_process, args=(task_queue, CANDIDATE_COUNT_PER_WORKER, w_id))
        p.start()
        workers[w_id] = p

    # 【关键点 4】主进程用 is_alive() 做底层兜底，
    # 能抓到 try/except 抓不到的硬崩溃（kill -9、段错误、被 OOM killer 杀）
    while any(p.is_alive() for p in workers.values()):
        time.sleep(0.2)
        for w_id, p in list(workers.items()):
            if not p.is_alive() and p.exitcode != 0:
                print(f"[操作系统层警报] 检测到考察进程-{w_id} 已硬崩溃, exitcode={p.exitcode}")
                # 补发崩溃信号，防止 Actor 傻等
                task_queue.put(
                    (
                        CRASH_SIGNAL,
                        w_id,
                        f"考察进程-{w_id} 被系统强制 kill (exitcode: {p.exitcode})",
                    )
                )
                workers.pop(w_id)

    # 所有考察进程都退场，通知 Actor 收尾
    stop_event.set()

    center.join()
    report = result_queue.get()

    print("\n" + "=" * 44)
    print(f"最终汇总结果   : {report['total_count']}")
    print(f"运行状态       : {report['status']}")
    print(f"崩溃的考察进程 : {report['crashed_workers']}")
    print("=" * 44)
    print("\n这套「Actor 统一状态 + 应用层异常上报 + 主进程 OS 层监控」三层结构，")
    print("是生产环境多进程任务系统的常用模板。")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——"最终汇总结果"会等于 4×30000=120000 吗？
#    如果不等，少的部分对应崩溃进程 2 处理到第几个候选人时挂的？"运行状态"呢？
# Q2（破坏）：把 L42 的 `worker_id == 2` 改成 `worker_id == 9` 再跑：
#    "运行状态"变成什么？"崩溃的考察进程"列表还是 [2] 吗？
# Q3（连接）：processing 章到此闭环：01-08 是单进程工具，09-10 是集群架构。
#    回看全书：线程（GIL 下并发）、进程（真并行）、共享对象（锁）、
#    队列（IPC）、Actor（集中状态）——在你的项目里各在什么场景出现？
