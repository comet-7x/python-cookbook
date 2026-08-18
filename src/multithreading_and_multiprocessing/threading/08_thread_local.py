"""线程 · thread-local

同一变量名在不同线程各持各值，跨线程互不串号。
"""

import threading
import time

# threading.local：同一个名字在每个线程持有不同的值，线程间互不串号
current_context = threading.local()


def handle_candidate(candidate_name: str, interviewer_name: str) -> None:
    # 首次赋值即绑定到本线程；其他线程看不到也不受其影响
    current_context.interviewer = interviewer_name

    for step in range(3):
        time.sleep(0.1)
        print(
            f"[{threading.current_thread().name}] "
            f"{candidate_name} 进入第 {step + 1} 轮, "
            f"记录面试官: {current_context.interviewer}"
        )


if __name__ == "__main__":
    # 三个线程各自绑定一位面试官，并行处理三位候选人
    pairs = [("张三", "陈面试官"), ("李四", "刘面试官"), ("王五", "赵面试官")]
    threads = [
        threading.Thread(target=handle_candidate, args=(c, i), name=f"处理-{c}") for c, i in pairs
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # 主线程从未赋值 interviewer，直接读会 AttributeError
    # 可以用 getattr 提供默认值兜底
    print(f"\n主线程读取: {getattr(current_context, 'interviewer', '<主线程没有绑定面试官>')}")
    print("结论: 线程间互不串号——每个处理线程都稳定记录了自己面试官的名字")
