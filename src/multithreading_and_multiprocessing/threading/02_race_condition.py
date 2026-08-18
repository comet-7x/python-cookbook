"""线程 · 数据竞争

5 个面试官并发累加评分记录数，对比加锁 vs 不加锁的丢失更新量级。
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
