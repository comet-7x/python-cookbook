"""线程 · Lock

互斥锁保护面试资源，对照 with 语法糖与 acquire/try/finally 两种写法。

学习目标
  1. 能说出哪些共享资源需要互斥锁来保护，以及不加锁时输出里会出现什么现象（对照 Q2）
  2. 能说清 with global_lock: 块在哪一行结束、锁在哪一刻释放，release 与 with 的对应关系
  3. 能解释 sleep(2) 放在锁块内的后果：后面的人必须等前面的人整场面试结束，锁的粒度决定等待的粒度
  4. 能复述加锁前后的输出时间线差异（串行「进…出、进…出」vs 并发「先进 5 行、后出 5 行」）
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：5 人各睡 2s 却串行执行，预测「所有面试完成」出现前一共会打印多少行
#    「进入/完成」？输出里「进入」行是 5 连排还是逐个交替？
# Q2（破坏）：把 L19 的 `with global_lock:` 注释掉、下方两行各缩进减一级再跑，
#    「进入」行还串行吗？总耗时变多少？
#    （实测：5 行「进入」先连排，总耗时从约 10s 降到约 2s）
# Q3（连接）：L21 展示的 interview_try 用 finally 兜底释放；下一站
#    04_rlock.py 里同一线程要"拿着锁再取一次锁"，会发生什么？
