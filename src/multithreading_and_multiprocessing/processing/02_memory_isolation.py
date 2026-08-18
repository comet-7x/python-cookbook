"""进程 · 内存隔离

每个子进程是完全独立的内存空间，变量默认互不可见。
"""

import os
from multiprocessing import Process, Queue

# 模块级全局变量，子进程拿到的是它的「副本」（spawn 按值拷贝 / fork 复制快照）
day_schedule_count = 42


# 1. 内存隔离：子进程改全局变量，主进程看不到
def worker_adjust_schedule():
    global day_schedule_count
    print(f"[子进程 {os.getpid()}] 启动时当日排班数 = {day_schedule_count}")
    day_schedule_count = 100  # 只改自己进程的副本
    print(f"[子进程 {os.getpid()}] 调整后当日排班数 = {day_schedule_count}")
    # return 的值也传不回主进程，跨进程通信只能靠参数/队列/管道


# 2. 跨进程传数据：用 Queue 回传考察结果
END = "END"  # 哨兵值：标记"本考察进程没有更多结果了"


def worker_assess(q: Queue, worker_id: int):
    """模拟一个考察进程：处理完候选人，把考察报告投回队列"""
    report = {
        "考察进程PID": os.getpid(),
        "编号": worker_id,
        "考察项目": [f"项目-{worker_id}-{i}" for i in range(1, 4)],
    }
    q.put(report)
    q.put(END)  # 每个 worker 都发一个结束信号


if __name__ == "__main__":
    print(f"HR 主进程 PID: {os.getpid()}")

    print("\n" + "=" * 40)
    print("1. 内存隔离演示")
    print("=" * 40)
    p = Process(target=worker_adjust_schedule)
    p.start()
    p.join()

    print(
        f"\n[主进程 {os.getpid()}] 我的当日排班数仍是 {day_schedule_count}，子进程的修改对我不可见"
    )
    print("结论：进程间内存互相隔离，跨进程共享必须显式使用共享对象或 IPC")

    print("\n" + "=" * 40)
    print("2. 用 Queue 把考察结果回传主进程")
    print("=" * 40)
    q = Queue()
    workers = [Process(target=worker_assess, args=(q, i)) for i in range(1, 4)]

    for w in workers:
        w.start()
    for w in workers:
        w.join()

    # 用哨兵值判断结束：收到 N 个 END 即全部取完（跨进程下 qsize/empty 不可靠）
    remaining = len(workers)
    print(f"\n[主进程 {os.getpid()}] 开始汇总考察报告：")
    while remaining > 0:
        item = q.get()
        if item == END:
            remaining -= 1
        else:
            print(" ", item)
