"""进程 · Queue 跨进程通信

生产者-消费者模型：queue 在进程间安全传递数据。

学习目标
  1. 能解释归档端为什么数 END 哨兵而不是用 q.empty() 判断取完：
     跨进程下 qsize/empty 为什么不可靠（macOS 无 maxsize 调 qsize 会抛异常）
  2. 能说出本文件 10 条"投递"和 10 条"收到"各来自哪个进程
     （看 PID），归档端自己又是不是独立进程
  3. 能解释 Queue/Pipe 为什么必须在主进程创建后经 args 传给子进程：
     spawn 下子进程 import 模块级对象会拿到什么
  4. 能对比本文件的 multiprocessing.Queue 与
     threading 章 03_lock.py 里线程安全的 queue.Queue：一个跨进程，一个跨线程
"""

import multiprocessing as mp
import os
from multiprocessing import Process, Queue

# 哨兵值：跨进程判断"队列已取完"的可靠方式
# （跨进程下 q.empty()/q.qsize() 不可靠，macOS 上无 maxsize 的 Queue 调 qsize 会抛 NotImplementedError）
END = "END"


# 1. Producer-Consumer：考察进程投队列，归档端取回
def submit_records(q: Queue, worker_id: int, count: int = 5):
    for i in range(count):
        record = f"[考察进程{worker_id}] 候选人-{worker_id}-{i} 考察完成"
        q.put(record)
        print(f"  [考察进程 {os.getpid()}] 投递 {record}")
    q.put(END)  # 结束哨兵


def archive(q: Queue, producer_count: int):
    """收到 producer_count 个 END 才停止"""
    while producer_count > 0:
        item = q.get()  # 阻塞等待
        if item == END:
            producer_count -= 1
            continue
        print(f"  [归档端 {os.getpid()}] 收到 {item}")


# 2. Pipe：主进程与各考察进程一对一回报
#    注意：Pipe/Queue 必须在主进程创建后经 args 传给子进程
#    spawn 下子进程若自己 import 模块级对象，拿到的是全新未关联对象，消息父进程收不到
def pipe_worker(conn, report_name: str):
    conn.send(f"考察进程{os.getpid()}：{report_name} 已生成")
    conn.close()


if __name__ == "__main__":
    print(f"HR 主进程 PID: {os.getpid()}")

    print("\n" + "=" * 40)
    print("1. Producer-Consumer：多考察进程 → 队列 → 归档端")
    print("=" * 40)
    q = mp.Queue()

    producers = [Process(target=submit_records, args=(q, i)) for i in (1, 2)]
    for pr in producers:
        pr.start()

    archiver = Process(target=archive, args=(q, 2))
    archiver.start()

    for pr in producers:
        pr.join()
    archiver.join()
    print()

    print("=" * 40)
    print("2. Pipe 单向回报（send/recv）")
    print("=" * 40)
    parent_conn, child_conn = mp.Pipe()

    p = Process(target=pipe_worker, args=(child_conn, "本周考察汇总"))
    p.start()
    p.join()

    msg = parent_conn.recv()  # 阻塞等待子端的 send
    print(f"  主进程收到: {msg}")
    parent_conn.close()
    print()

    print("=" * 40)
    print("3. 传参规范：共享对象用 args 传，不用模块级全局")
    print("=" * 40)
    print("Queue/Value/Array/Lock 都应在主进程创建，再通过 Process 的 args 传入。")
    print("挂在模块级让子进程直接用，spawn 下拿到的是未初始化对象，与主进程毫无关联，行为未定义。")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——"投递"会打印几行、"收到"会打印几行？
#    收到的 10 条一定先收完进程 1 再收进程 2 吗？对照上面的输出核对。
# Q2（破坏）：把 L64 的 `args=(q, 2)` 改成 `args=(q, 3)` 再跑：
#    "收到"还会打印吗？打印完之后程序是正常退出还是卡住？为什么？
# Q3（连接）：Queue 传的是"数据的副本"（pickle 序列化）。
#    如果想让多个进程改"同一份" dict，06_manager.py 的 Manager 给出了答案。
