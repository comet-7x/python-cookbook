"""进程 · 信号

SIGTERM/SIGKILL 终止进程，signal handler 让进程优雅退出。
"""

import os
import signal
import time
from multiprocessing import Process


def plain_location_worker(location: str):
    """普通 worker：不处理任何信号"""
    print(f"  [{location} 地点进程 {os.getpid()}] 开始值班")
    time.sleep(60)  # 长时间值班，等主进程决定去留
    print("  不会走到这里")


def graceful_location_worker(location: str):
    """处理 SIGTERM：清理资源后以 0 退出"""

    def cleanup_and_exit(signum, frame):
        print(f"  [{location} 地点进程 {os.getpid()}] 收到信号 {signum}，关闭会议室后退出")
        os._exit(0)  # 以 0 退出，主进程看到的 exitcode 就是 0

    signal.signal(signal.SIGTERM, cleanup_and_exit)
    print(f"  [{location} 地点进程 {os.getpid()}] 开始值班（已注册 SIGTERM 处理器）")
    time.sleep(60)


def will_crash():
    raise RuntimeError("考察进程发生未捕获的致命异常")


if __name__ == "__main__":
    print(f"HR 主进程 PID: {os.getpid()}\n")

    # 1. terminate() 杀普通进程 → 被信号杀死
    print("=== 1. p.terminate() 关闭普通面试地点进程 ===")
    p = Process(target=plain_location_worker, args=("3号会议室",))
    p.start()
    time.sleep(1)
    p.terminate()  # 发送 SIGTERM
    p.join()
    # SIGTERM 未注册处理器时默认立刻终止；exitcode 为负，-15 即被 SIGTERM 杀死
    print(f"  exitcode = {p.exitcode}   (负数 = 被信号杀死，-15 即 SIGTERM)")
    print()

    # 2. 处理器把信号转成 os._exit(0) → exitcode 0
    print("=== 2. terminate() 关闭已注册 SIGTERM 处理器的地点进程 ===")
    g = Process(target=graceful_location_worker, args=("5号会议室",))
    g.start()
    time.sleep(1)
    g.terminate()
    g.join()
    print(f"  exitcode = {g.exitcode}   (处理器执行了 os._exit(0))")
    print()

    # 3. exitcode > 0：进程内未捕获异常退出
    print("=== 3. 崩溃检测 ===")
    print("（下面会自动打印一段子进程的 traceback，这是 Python 的正常行为）\n")
    c = Process(target=will_crash)
    c.start()
    c.join()
    print(f"  未捕获异常 exitcode = {c.exitcode}   (1)")
    print("  生产做法: join 后检查 p.exitcode != 0，按业务决定重试/告警")
    print()

    # 4. join(timeout) 实现超时回收
    print("=== 4. join(timeout) 超时回收 ===")
    s = Process(target=plain_location_worker, args=("7号会议室",))
    s.start()
    if s.join(timeout=1.5):  # 1.5s 内跑完返回 True
        print("  1.5s 内正常跑完（本例不会发生）")
    else:
        print("  1.5s 未完成值班，执行 terminate() 回收")
        s.terminate()
        s.join()
        print(f"  已回收，exitcode = {s.exitcode}")

    print("\n总结:")
    print("- exitcode == 0 : 正常退出（或被处理器转化为正常退出）")
    print("- exitcode > 0  : sys.exit(N) / 未捕获异常退出")
    print("- exitcode < 0  : 被信号杀死，-15=SIGTERM, -9=SIGKILL")
    print("- 硬崩溃 (kill -9 / 段错误) 任何处理都拦不住，只能靠主进程查 is_alive + exitcode")
