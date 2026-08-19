"""进程 · 共享数组

多个进程各写自己负责的切片，对比加锁 vs 不加锁的丢失更新。

学习目标
  1. 能说出 Array 与 Value 在锁上的关键差异：Value 默认自带锁，
     Array 的 lock 默认是什么（None），对写复合操作意味着什么
  2. 能解释为什么"单元素读写"不用加锁（第 1 节 3 个进程读到一致的值），
     而 `shared_rooms[0] += 1` 就必须加锁
  3. 能说出 Array 没有内置锁，那它凭什么做到单元素读写原子
     （提示：底层 ctypes 的指针解引用是单条机器指令）
  4. 能解释"分片"为什么天然零锁：每个进程只写自己负责的元素
     时，还有没有"读-改-写"撞车的可能
"""

import os
from multiprocessing import Array, Lock, Process

# 共享一块「面试室状态表」：arr[room_id] = 该室候场人数
ROOM_COUNT = 4
INCR_COUNT = 1_000_000  # 次数取大以暴露竞争


# 1. 单元素读写：array[i] 单元素读写是原子的（底层 ctypes），无需加锁
def worker_read_shared(shared_rooms):
    print(f"[进程 {os.getpid()}] 读取 1 号面试室当前人数 = {shared_rooms[0]}")


# 2. 复合操作：+= 仍是「读-改-写」三步，必须加锁
def worker_incr_no_lock(shared_rooms):
    for _ in range(INCR_COUNT):
        shared_rooms[0] += 1


def worker_incr_with_lock(shared_rooms, lock):
    for _ in range(INCR_COUNT):
        with lock:
            shared_rooms[0] += 1


# 3. 分片：每个进程只写自己负责的面试室，天然无竞争、零锁
def worker_fill_rooms(shared_rooms, start: int, end: int):
    """给 start~end 的面试室各登记 5 人（只写自己负责的元素）"""
    for room in range(start, end):
        shared_rooms[room] = shared_rooms[room] + 5


if __name__ == "__main__":
    print(f"HR 主进程 PID: {os.getpid()}")

    print("\n" + "=" * 40)
    print("1. 单元素读写（原子，无需锁）")
    print("=" * 40)
    rooms = Array("i", [0] * ROOM_COUNT)
    procs = [Process(target=worker_read_shared, args=(rooms,)) for _ in range(3)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    print(f"主进程看到的 1 号面试室人数 = {rooms[0]}")
    print()

    print("=" * 40)
    print("2. 复合操作 += （Array 默认无锁！）")
    print("=" * 40)
    print("注意：Array 与 Value 不同，默认 lock=None，不加锁必丢更新\n")

    # 2a. 无锁：5 个进程同时给 1 号面试室登记，预期丢失
    rooms = Array("i", [0] * ROOM_COUNT)
    procs = [Process(target=worker_incr_no_lock, args=(rooms,)) for _ in range(5)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    print(f"无锁: 1 号面试室人数 = {rooms[0]}   (预期 5_000_000，必定丢失)")

    # 2b. 加锁：正确结果
    rooms = Array("i", [0] * ROOM_COUNT)
    lock = Lock()
    procs = [Process(target=worker_incr_with_lock, args=(rooms, lock)) for _ in range(5)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    print(f"加锁: 1 号面试室人数 = {rooms[0]}   (预期 5_000_000)")
    print()

    print("=" * 40)
    print("3. 面试室分片（各自维护自己负责的室，零锁）")
    print("=" * 40)
    rooms = Array("i", [0] * ROOM_COUNT)
    # 4 个进程，每人负责 1 间室
    procs = [Process(target=worker_fill_rooms, args=(rooms, i, i + 1)) for i in range(ROOM_COUNT)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    print(f"登记后各室人数: {list(rooms[:ROOM_COUNT])}")
    print(f"全部正确: {all(rooms[i] == 5 for i in range(ROOM_COUNT))}")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——第 3 节"登记后各室人数"会打印 [5,5,5,5] 吗？
#    第 2 节的"无锁"那行，接近 5000000 还是明显偏小？对照上面的输出核对。
# Q2（破坏）：把 L37 的 `with lock:` 注释掉再跑："加锁"那行的人数
#    从 5000000 变成多少？和第 2 节"无锁"那行比，数值关系符合预期吗？
# Q3（连接）：Value/Array 只能共享"固定格子"，传任意对象要靠
#    05_queue_ipc.py 的 Queue；想直接"共享"一张会变的 dict 则看 06_manager.py。
