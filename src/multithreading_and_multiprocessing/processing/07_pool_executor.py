"""进程 · 进程池

ProcessPoolExecutor / ThreadPoolExecutor / 串行 三者耗时对比，CPU vs I/O 型选池。

学习目标
  1. 能解释为什么 I/O 密集（下载简历）线程池就够了：sleep 期间 GIL 被释放，
     多线程照样重叠；再解释为什么第 2 节 CPU 密集时线程池 ≈ 串行
  2. 能读出第 2 节三行耗时（串行 / 线程池 / 进程池）并解释比例：
     进程池为什么能接近 4 倍加速，而线程池几乎不行
  3. 能说出 submit + as_completed 与 map 的区别：完成顺序 vs 结果顺序
  4. 能解释进程池里"函数必须顶层、可 pickle"这条限制来自哪里
     （回到 processing/01 的 spawn 序列化）
"""

import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


# I/O 密集型：拉取候选人简历（模拟网络下载）
def fetch_resume(candidate_name: str, seconds: float = 0.5) -> str:
    time.sleep(seconds)
    return f"{candidate_name} 的简历下载完成"


# CPU 密集型：简历综合评分（大量数值计算）
def score_resume(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * (i + 1)
    return total


def run_serial(fn, tasks, label: str) -> None:
    start = time.perf_counter()
    for task in tasks:
        fn(*task)
    elapsed = time.perf_counter() - start
    print(f"{label:<34} 耗时 {elapsed:6.2f}s")


def run_pool(executor, fn, tasks, label: str) -> None:
    # submit 逐个提交，as_completed 谁先完成先处理谁
    start = time.perf_counter()
    futures = [executor.submit(fn, *task) for task in tasks]
    last_result = None
    for f in as_completed(futures):
        last_result = f.result()  # 负责传播子任务异常
    elapsed = time.perf_counter() - start
    print(f"{label:<34} 耗时 {elapsed:6.2f}s   (最后完成: {last_result})")


def run_map(executor, fn, iterable, label: str) -> None:
    # map 按输入顺序批量提交，结果按顺序返回
    start = time.perf_counter()
    results = list(executor.map(fn, iterable))
    elapsed = time.perf_counter() - start
    print(f"{label:<34} 耗时 {elapsed:6.2f}s   (map 结果数: {len(results)})")


if __name__ == "__main__":
    cores = mp.cpu_count()
    print(f"CPU 核心数: {cores}\n")

    # 1. I/O 密集：GIL 在 sleep 期间会被释放，线程池并发即可
    candidates = [("张三",), ("李四",), ("王五",), ("赵六",)]
    print("=== 1. I/O 密集型（4 份简历 × 0.5s 模拟下载）===")
    run_serial(fetch_resume, candidates, "串行下载")

    with ThreadPoolExecutor(max_workers=4) as tp:
        run_pool(tp, fetch_resume, candidates, "线程池 (max_workers=4)")
    with ProcessPoolExecutor(max_workers=4) as pp:
        run_map(pp, fetch_resume, [c for (c,) in candidates], "进程池 (max_workers=4, map)")
    print("结论: I/O 密集用线程池即可，进程池反而多付进程启动开销\n")

    # 2. CPU 密集：GIL 让多线程轮流执行，线程池 ≈ 串行，必须用进程池
    SCORE_ARG = 15_000_000
    scores = [(SCORE_ARG,)] * 4
    print(f"=== 2. CPU 密集型（4 份简历各做 {SCORE_ARG:,} 次评分计算）===")
    run_serial(score_resume, scores, "串行评分")

    with ThreadPoolExecutor(max_workers=4) as tp:
        run_pool(tp, score_resume, scores, "线程池 (max_workers=4)")
    with ProcessPoolExecutor(max_workers=4) as pp:
        run_pool(pp, score_resume, scores, "进程池 (max_workers=4)")
    print("结论: CPU 密集必须用进程池绕过 GIL，线程池几乎无加速\n")

    print("=== 3. 使用要点 ===")
    print("- 选池: I/O 密集 → ThreadPool; CPU 密集 → ProcessPool")
    print(f"- 不传 max_workers 时: 线程池默认 min(32, 核心数+4); 进程池默认 {cores} (cpu_count)")
    print("- 进程池的函数必须可序列化（顶层函数），参数和返回值也要可 pickle")
    print("- 任务多且很轻量时，进程启动开销可能超过计算本身，考虑分批提交")
    print("- future.result(timeout=...) 可以防止主线程无限期卡死在某个任务上")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——第 1 节串行下载约 2s，线程池 (max_workers=4)
#    约几秒？第 2 节串行评分约 1.5s，线程池会快多少？对照上面的输出核对。
# Q2（破坏）：把 L70 的 `max_workers=4` 改成 `max_workers=1` 再跑：
#    第 1 节"线程池"那行的耗时变成多少（和串行比）？第 2 节会受影响吗？
# Q3（连接）：池解决的是"怎么并发地干"，不解决"进程崩了怎么办"。
#    08_process_signals.py 开始处理进程的生死：信号、崩溃、超时回收。
