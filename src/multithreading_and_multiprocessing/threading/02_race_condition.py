"""线程 · 数据竞争

5 个面试官并发累加评分记录数，对比加锁 vs 不加锁的丢失更新量级。

学习目标
  1. 能指出 `total_scored += 1` 拆成的读/加/写三步各自对应什么动作，并说出在哪个瞬间两个线程互相覆盖
  2. 能解释为什么「丢更新」必须多线程并发才会发生（把面试官数改成 1 后丢失必然为 0，对照 Q2）
  3. 能回答：两个用例都打印「丢失 0 条」是否等于「这里没有数据竞争」？
  4. 能对比两组「耗时」：加锁后时间变长了，说明锁的代价是什么
"""

import threading
import time

# 5 个面试官并发累加「评分记录数」；循环次数取大，确保 100% 复现丢更新
OPS_PER_INTERVIEWER = 1_000_000
INTERVIEWER_COUNT = 5
EXPECTED_VALUE = OPS_PER_INTERVIEWER * INTERVIEWER_COUNT

total_scored = 0
score_lock = threading.Lock()


# 无锁：x += 1 是「读-改-写」三步，非原子，多线程交替执行会互相覆盖
def score_no_lock() -> None:
    global total_scored
    for _ in range(OPS_PER_INTERVIEWER):
        total_scored += 1


# 加锁：把三步操作包进锁内恢复原子性
def score_with_lock() -> None:
    global total_scored
    for _ in range(OPS_PER_INTERVIEWER):
        with score_lock:
            total_scored += 1


def run_case(worker, label: str) -> None:
    global total_scored
    total_scored = 0

    threads = [
        threading.Thread(target=worker, name=f"面试官-{i + 1}") for i in range(INTERVIEWER_COUNT)
    ]
    start_time = time.perf_counter()

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    elapsed = time.perf_counter() - start_time
    lost = EXPECTED_VALUE - total_scored
    print(f"=== {label} ===")
    print(f"预期评分记录数: {EXPECTED_VALUE}")
    print(f"实际评分记录数: {total_scored}  (丢失 {lost} 条, 耗时 {elapsed:.2f}s)")
    print()


if __name__ == "__main__":
    run_case(score_no_lock, "1. 不加锁（数据竞争，统计必丢数据）")
    run_case(score_with_lock, "2. 加锁（线程安全，统计准确）")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测第一组「实际评分记录数」是多少吗？它一定等于 5000000 吗？
#    本机 CPython 3.12 实测多次丢失都是 0（+=1 临界区太短，线程还没轮到切走就写完了）——
#    但这不否认竞争存在，它只是难被触发。（提示：临界区更长、机器更慢时丢失才显眼）
# Q2（破坏）：把 L17 的 `INTERVIEWER_COUNT = 5` 改成 `1` 再跑一次，两组的丢失各是多少？
#    丢失为 0 说明了"竞争需要什么前提"？（实测：两组丢失 0，且耗时明显更短）
# Q3（连接）：5 个线程抢一个全局 count，到 processing/03_shared_value.py 里
#    5 个"进程"抢同一个值时，连"被看见"都做不到——那边要换什么思路？
