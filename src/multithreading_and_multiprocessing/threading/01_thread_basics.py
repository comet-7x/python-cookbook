"""线程 · 创建基础

两种方式创建线程（target 函数 / 继承 Thread 重写 run）与 start/join 生命周期。
重点看两处输出：两任务共 3s 但总耗时 ≈2s（它们在同时跑）、导出线程只有"开始"没有"完毕"。

学习目标
  1. 能用一句话说出"线程是什么"，并指出"我正在读的代码"由哪个线程执行
     （线索：每个 print 的 [名字] 前缀）
  2. 能分别指出两种创建方式里"线程要执行的逻辑"写在哪；说清 start() 与 run() 的区别
  3. 能解释 t1.join() 是"谁在等谁"，并解释两任务总耗时 ≈2s 而不是 3s
  4. 能解释 daemon 导出线程为什么只有"开始"没有"完毕"
"""

import threading
import time

# ── 先认识"线程" ────────────────────────────────────────────
# 程序启动时就有一个线程（主线程），脚本从上到下的代码默认都由它执行。
# threading.current_thread() 回答"这行代码是哪个线程在执行"，.name 是它的名字。
# 下面每个 print 都带 [名字] 前缀，就是为了让你看清每行是谁打的。


# 方式 A：把函数"寄存"给线程，start() 后新线程醒来执行 target
def screen_resumes(candidate_name: str, seconds: float) -> None:
    print(f"[{threading.current_thread().name}] 开始初筛 {candidate_name} 的简历")
    time.sleep(seconds)  # 模拟耗时；sleep 期间线程让出 CPU，别的线程才有机会跑
    print(f"[{threading.current_thread().name}] 初筛完成 {candidate_name}")


# 方式 B：继承 Thread——__init__ 存参数，run() 就是"寄存的函数"本体
class InterviewExporter(threading.Thread):
    """后台导出线程：run() 的角色等价于方式 A 里 target 指向的函数。"""

    def __init__(self, report_name: str, seconds: float):
        # daemon 标志必须在 start() 之前设置，start 后再改会 RuntimeError
        super().__init__(name=f"导出-{report_name}", daemon=True)
        self.report_name = report_name
        self.seconds = seconds

    def run(self):
        # 直接调 run() 不会开新线程（等同于在当前线程里普通调用），只有 start() 会
        print(f"[{self.name}] 开始生成 {self.report_name} 报告")
        time.sleep(self.seconds)
        print(f"[{self.name}] 报告生成完毕")


if __name__ == "__main__":
    print(f"当前是主线程：{threading.current_thread()}")

    # target=要执行的函数，args=传给它的参数，name=起别名（print 前缀用）
    t1 = threading.Thread(target=screen_resumes, args=("张三", 2), name="初筛-A")
    t2 = threading.Thread(target=screen_resumes, args=("李四", 1), name="初筛-B")

    t0 = time.perf_counter()  # 计时起点：用总耗时验证"它们是否真的同时在跑"

    t1.start()  # 只有 start() 真正开新线程；返回后 t1 已在后台跑，不卡主线程
    t2.start()
    # ↑ 此刻三个线程（主/A/B）都活着：A 要 2s、B 要 1s，主线程只继续往下走
    print(f"t1 is_alive: {t1.is_alive()}")  # True：还在后台跑

    t1.join()  # join = "调用它的线程"停下来等对方：是主线程在等 t1，不是 t2 在等
    print(f"t1 is_alive: {t1.is_alive()}")  # False：t1 已结束；t2 那时多半早跑完了
    t2.join()

    # 两任务加起来 3s，总耗时却 ≈2s（最长的一个）——时间重叠了，证明是并发
    # GIL 只保证同一瞬间一个线程执行字节码，睡觉中的线程不占 CPU，时间照样重叠
    print(f"总耗时 {time.perf_counter() - t0:.2f}s（串行则 ≈3s）")

    # ── daemon：会被牺牲的后台线程 ─────────────────────────────
    # 解释器退出规则：主线程代码跑完后，只等"非 daemon"线程全部结束；
    # daemon 线程一个都不等，程序直接退出、它们当场被杀（不是安静地跑完）。
    # 所以下面只会打印"开始"，永远不会打印"完毕"——
    # 适合日志/心跳这类可中断任务，关键工作千万别交给 daemon 线程。
    exporter = InterviewExporter("本周面试汇总", 5)
    exporter.start()
    print("主线程即将结束，daemon 导出线程（还剩 5s）将被强制终止")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测一下——"总耗时"会打印 2s 还是 3s？
#    t1 is_alive 会先打印 True 还是 False？对照上面的输出核对。
#    （提示：2s 还是 3s 取决于两个任务是"同时跑"还是"前后脚"）
# Q2（破坏）：改完再跑，回答三个小问：
#    a. 把 L30 的 daemon=True 改成 False —— 输出多出一行什么？
#       墙钟从约 2s 变成约几秒？
#    b. 把 t1.join() 和 t2.join() 两行都注释掉 —— 最后那个
#       "is_alive" 打印变了没有？"总耗时"变成多少？输出顺序变了吗？
# Q3（连接）：daemon 线程"跑一半被杀"，若它正在往数据库写关键数据会怎样？
#    02_race_condition.py 处理的不是"被杀"，而是更常见的"没被杀也写错了"。
