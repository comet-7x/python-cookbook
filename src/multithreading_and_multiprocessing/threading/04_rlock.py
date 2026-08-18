"""线程 · RLock

可重入锁：同一线程可多次 acquire 不阻塞，防止嵌套调用死锁。
"""

import threading
import time

interview_lock = threading.RLock()


def log_entry(name: str) -> None:
    with interview_lock:
        print(f"[{name}] 的面试已开始")


def interview_with(name: str) -> None:
    with interview_lock:
        print(f"[{name}] 正在面试...")
        time.sleep(1)
        log_entry(name)  # 内部再次 acquire 同一把锁：RLock 允许，Lock 会死锁
        time.sleep(1)
        print(f"[{name}] 面试结束")
    # 重入是计数的：每 acquire 一次就得 release 一次，归零才真正释放


# acquire/try/finally 写法（与 with 等价，适合锁内代码可能抛异常的场景）
def interview_try(name: str) -> None:
    error_occurred = False
    interview_lock.acquire()
    try:
        print(f"[{name}] 进入房间")
        time.sleep(1)
        log_entry(name)
        time.sleep(1)
    except Exception:
        error_occurred = True
        raise
    finally:
        interview_lock.release()
        if not error_occurred:
            print(f"[{name}] 离开房间")


if __name__ == "__main__":
    names = ["张三", "李四", "王五", "赵六", "钱七"]
    threads = [threading.Thread(target=interview_with, args=(name,)) for name in names]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("所有面试结束")
