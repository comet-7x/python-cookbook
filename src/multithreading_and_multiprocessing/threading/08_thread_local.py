"""线程 · thread-local

同一变量名在不同线程各持各值，跨线程互不串号。

学习目标
  1. 能解释「同一变量名各持各值」：threading.local 给每个线程一份独立存储，别的线程读不到
  2. 能回答：主线程读 interviewer 为什么拿不到值，getattr 的默认值兜底解决了什么
  3. 能对比 thread-local 与「全局变量 + 锁」：一个靠隔离、一个靠互斥，分别适合什么
  4. 能举一个用 thread-local 的典型场景（每请求上下文 / 数据库连接）并说出它的代价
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：三个线程名是「处理-张三/李四/王五」，运行前预测：谁先打出第 1 轮？
#    每行的「记录面试官」和该行开头 [线程名] 里的候选人是谁对应的？
#    （对照：张三↔陈、李四↔刘、王五↔赵，全程无一人串号）
# Q2（破坏）：把 L21 的 `current_context.interviewer = interviewer_name` 注释掉再跑
#    ——实测：三个线程几乎立刻抛 AttributeError: no attribute 'interviewer'（各自
#    的 local 里从没存过值），但主线程那行兜底照打、结论行照打，程序以 0 退出。
# Q3（连接）：thread-local 靠"每线程一份"隔离数据；若换成两个"进程"各跑一遍，
#    它们连同一份 local 都没有——见 processing/02_memory_isolation.py。
