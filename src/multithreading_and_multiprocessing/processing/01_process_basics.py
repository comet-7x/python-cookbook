"""进程 · 创建基础

start/join/is_alive，spawn 下 worker 必须顶层定义（pickle 序列化）。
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
