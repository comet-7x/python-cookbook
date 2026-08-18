"""线程 · Lock

互斥锁保护面试资源，对照 with 语法糖与 acquire/try/finally 两种写法。
"""

import threading
import time

global_lock = threading.Lock()


def interview_with(name: str) -> None:
    with global_lock:
        print(f"[{name}] 进入面试房间，开始面试")
        time.sleep(2)
    print(f"[{name}] 面试完成，离开房间")


# acquire/try/finally 写法：finally 保证锁内抛异常也能释放（with 语法糖即此写法，
# __main__ 只用 with 版，此处单独展示）
def interview_try(name: str) -> None:
    error_occurred = False
    global_lock.acquire()
    try:
        print(f"[{name}] 进入面试房间，开始面试")
        time.sleep(2)
    except Exception:
        error_occurred = True
        raise
    finally:
        global_lock.release()
        if not error_occurred:
            print(f"[{name}] 面试结束，离开房间")


if __name__ == "__main__":
    names = ["张三", "李四", "王五", "赵六", "钱七"]

    threads = [threading.Thread(target=interview_with, args=(name,)) for name in names]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("所有面试完成")
