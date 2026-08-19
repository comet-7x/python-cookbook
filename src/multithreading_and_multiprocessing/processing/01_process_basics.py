"""进程 · 创建基础

start/join/is_alive，spawn 下 worker 必须顶层定义（pickle 序列化）。

学习目标
  1. 能解释为什么 start_location_session 必须定义在顶层：spawn 下把它换成 lambda
     或 __main__ 块里的局部函数，start() 会报什么错
  2. 能回答 p1.join() 是"谁在等谁"，并解释输出里 p1 is_alive 先打印 True
     后打印 False 各发生在什么时刻
  3. 能解释 daemon 巡检进程为什么只打印"巡检开始"没有"巡检结束"；预判
     L54 的 daemon=True 改成 False 后输出会多出什么（可用 Q2 实测）
  4. 能指出输出里主进程与两个子进程 PID 各不相同，并说出进程与线程在
     "被创建的那个东西"（内存空间）上的本质区别
"""

import multiprocessing as mp
import os
import time


# 【重点】worker 必须在模块顶层定义：
# spawn 下它会被 pickle 序列化传给子进程，局部函数/lambda/类方法都无法序列化
def start_location_session(location: str) -> None:
    print(f"[面试地点-{location}] 子进程启动, PID={os.getpid()}")


def long_running_task(seconds: float) -> None:
    print(f"后台监控进程开始巡检 (PID={os.getpid()})，计划耗时 {seconds}s")
    time.sleep(seconds)
    print("巡检结束")


if __name__ == "__main__":
    print(f"HR 主进程 PID: {os.getpid()}")
    print(f"启动方式: {mp.get_start_method()}  # macOS/Windows 默认 spawn, Linux 默认 fork")

    # 1. 基础创建与 start：每个面试地点一个负责进程
    p1 = mp.Process(target=start_location_session, args=("3号会议室",))
    p2 = mp.Process(target=start_location_session, args=("5号会议室",), name="地点-5号")
    p1.start()
    p2.start()

    # 2. is_alive：子进程刚启动还没结束，为 True
    print(f"p1 is_alive: {p1.is_alive()}")

    # 3. join：主进程等待子进程结束
    p1.join()
    p2.join()
    # join 后 is_alive 为 False，exitcode 0 代表正常退出
    print(f"p1 is_alive: {p1.is_alive()}, exitcode: {p1.exitcode}")

    # 4. daemon 进程：主进程结束时被无条件杀死，不等它跑完
    #    适合后台巡检；daemon 进程不能再 start 自己的子进程
    watchdog = mp.Process(target=long_running_task, args=(5.0,), daemon=True)
    watchdog.start()
    print("HR 主进程即将结束，daemon 巡检进程(还剩约5s)将被强制终止")
    # 故意不 join：主脚本一结束 daemon 立刻被杀，看不到它打印"巡检结束"
    # 若 join 了，主进程会傻等 5 秒，daemon 就白设了

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——p1 join 完后 exitcode 是几？两个子进程的 PID
#    和"HR 主进程 PID"相同还是不同？对照上面的输出核对。
# Q2（破坏）：把 L54 的 `daemon=True` 改成 `daemon=False` 再跑：输出多出哪两行？
#    整个进程从"打印完最后一行就退出"变成要再等约几秒？为什么？
# Q3（连接）：本文件只演示了子进程"正常跑完、exitcode 0"；
#    02_memory_isolation.py 会追问一个更根本的问题：子进程里改的变量，主进程还能看到吗？
