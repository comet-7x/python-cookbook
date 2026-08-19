"""进程 · 共享单值

Value 共享整数，对比不加锁 / 内置锁 / 外部 Lock 三种方式。

学习目标
  1. 能解释为什么 `shared_val.value += 1` 不加锁必丢更新：读-改-写三步
     里哪一步被别的进程插队
  2. 能说出场景 1 的实际值为什么每次运行都不一样（能落在哪个范围），
     而场景 2/3 为什么每次都是 5000000
  3. 能说清 `val.get_lock()` 与外部 Lock 的差异：Value 的内置锁由谁创建、
     默认开不开；什么情况下必须改用外部 Lock（两个共享对象的组合状态）
  4. 能解释 `Value("i", 0, lock=False)` 的 lock=False 是什么意思，
     不加它直接演示"不加锁"会有什么问题（get_lock 仍可拿到锁）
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——场景 1 丢更新后的"实际面试场次"，更接近 5000000
#    还是更接近 1000000（只剩约一个进程的贡献）？场景 2 会打印多少？
# Q2（破坏）：把 L34 的 `with shared_val.get_lock():` 注释掉再跑：
#    场景 2 的"实际面试场次"从 5000000 变成多少？和场景 1 比是多是少？
#    两个场景代码现在只差一行，输出现象为什么一样了？
# Q3（连接）：Value 只是"一个格子"。要共享一整张表、让各进程写各自的列，
#    04_shared_array.py 会用 Array，并演示"分片"为什么能零锁。
