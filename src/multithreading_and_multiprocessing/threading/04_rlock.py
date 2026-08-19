"""线程 · RLock

可重入锁：同一线程可多次 acquire 不阻塞，防止嵌套调用死锁。

学习目标
  1. 能解释「可重入」：同一线程第二次 acquire 同一把锁时，RLock 会发生什么，Lock 又会发生什么
  2. 能指出本文件的嵌套取锁点：外层面试函数持锁期间，内层 log_entry 又取了一次同一把锁
  3. 能解释 RLock 的计数机制：acquire n 次要 release n 次，为什么必须归零才真正释放
  4. 能判断：如果 log_entry 用的是一把「不同的」锁，程序还会死锁吗？为什么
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：每个候选人持锁期间还会调 log_entry 再取一次锁，运行前预测：
#    程序能正常跑完吗？每人的三行「正在面试…/已开始/面试结束」会互相穿插吗？
# Q2（破坏）：把 L15 的 `threading.RLock()` 改成 `threading.Lock()` 再跑——
#    实测：程序卡死在第一个候选人（死锁），必须手动强制结束进程才停下来。
#    这证明"可重入"救的是哪个瞬间的哪次 acquire？
# Q3（连接）：RLock 让"同线程"重入安全，可"不同进程"各有各的内存，
#    想共享同一把锁或同一个计数器怎么办？见 processing/02_memory_isolation.py。
