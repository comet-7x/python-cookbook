"""进程 · 共享单值

Value 共享整数，对比不加锁 / 内置锁 / 外部 Lock 三种方式。
"""

import os
from multiprocessing import Lock, Process, Value

# 5 个考察进程并发累加「共享评分表」的面试场次；次数取大，无锁场景 100% 丢更新
LOOP_COUNT = 1_000_000
PROCESS_COUNT = 5
EXPECTED_VALUE = LOOP_COUNT * PROCESS_COUNT


# 1. 不加锁：value += 1 是「读-改-写」复合操作，多进程互相覆盖
def worker_no_lock(shared_val):
    for _ in range(LOOP_COUNT):
        shared_val.value += 1


# 2. Value 内置锁（推荐）：Value 默认自带锁，get_lock() 即取用
def worker_get_lock(shared_val):
    for _ in range(LOOP_COUNT):
        with shared_val.get_lock():  # 保护复合操作的原子性
            shared_val.value += 1


# 3. 外部 Lock：需要整体保护多个共享对象时，必须用同一把外部锁
#    （各自 get_lock() 保护不了对象间的组合状态）
def worker_with_lock(shared_val, lock):
    for _ in range(LOOP_COUNT):
        with lock:
            shared_val.value += 1


def main_no_lock():
    val = Value("i", 0, lock=False)  # 显式关掉内置锁，纯粹演示裸奔竞争
    processes = [Process(target=worker_no_lock, args=(val,)) for _ in range(PROCESS_COUNT)]

    for p in processes:
        p.start()
    for p in processes:
        p.join()

    lost = EXPECTED_VALUE - val.value
    print("预期面试场次 : " + str(EXPECTED_VALUE))
    print(f"实际面试场次 : {val.value}   <-- 丢失 {lost} 次，数据竞争实锤")


def main_get_lock():
    val = Value("i", 0)  # 默认 lock=True，自带 get_lock()
    processes = [Process(target=worker_get_lock, args=(val,)) for _ in range(PROCESS_COUNT)]

    for p in processes:
        p.start()
    for p in processes:
        p.join()

    print("预期面试场次 : " + str(EXPECTED_VALUE))
    print(f"实际面试场次 : {val.value}   <-- 稳定正确")


def main_with_lock():
    lock = Lock()
    val = Value("i", 0, lock=False)  # 关掉内置锁，纯靠外部 lock
    processes = [Process(target=worker_with_lock, args=(val, lock)) for _ in range(PROCESS_COUNT)]

    for p in processes:
        p.start()
    for p in processes:
        p.join()

    print("预期面试场次 : " + str(EXPECTED_VALUE))
    print(f"实际面试场次 : {val.value}   <-- 稳定正确")


if __name__ == "__main__":
    print(f"HR 主进程 PID: {os.getpid()}")
    print("Value 类型: 'i' = 有符号 int（其他可用 'd' 浮点、'l' long、'c' 字符）\n")

    print("=" * 40)
    print("场景 1：不加锁（数据竞争）")
    print("=" * 40)
    main_no_lock()
    print()

    print("=" * 40)
    print("场景 2：Value 内置锁 val.get_lock()（推荐）")
    print("=" * 40)
    main_get_lock()
    print()

    print("=" * 40)
    print("场景 3：外部 Lock")
    print("=" * 40)
    main_with_lock()
