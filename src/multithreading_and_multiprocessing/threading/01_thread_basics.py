"""线程 · 创建基础

两种方式创建线程（target 函数 / 继承 Thread 重写 run），start/join 生命周期。
"""

import threading
import time


# 方式 A：传函数，start() 在新线程里执行 target
def screen_resumes(candidate_name: str, seconds: float) -> None:
    print(f"[{threading.current_thread().name}] 开始初筛 {candidate_name} 的简历")
    time.sleep(seconds)
    print(f"[{threading.current_thread().name}] 初筛完成 {candidate_name}")


# 方式 B：继承 Thread 重写 run，用于后台报告导出
class InterviewExporter(threading.Thread):
    def __init__(self, report_name: str, seconds: float):
        # daemon 必须在 start() 之前设置
        super().__init__(name=f"导出-{report_name}", daemon=True)
        self.report_name = report_name
        self.seconds = seconds

    def run(self):
        print(f"[{self.name}] 开始生成 {self.report_name} 报告")
        time.sleep(self.seconds)
        print(f"[{self.name}] 报告生成完毕")


if __name__ == "__main__":
    print(f"当前是主线程：{threading.current_thread()}")

    t1 = threading.Thread(target=screen_resumes, args=("张三", 2), name="初筛-A")
    t2 = threading.Thread(target=screen_resumes, args=("李四", 1), name="初筛-B")

    t1.start()  # 启动用 start()；直接调 run() 不会开新线程，而是在当前线程同步执行
    t2.start()
    print(f"t1 is_alive: {t1.is_alive()}")  # start 后为 True

    t1.join()  # 阻塞直到 t1 结束
    print(f"t1 is_alive: {t1.is_alive()}")  # join 后为 False
    t2.join()

    # daemon 线程：主线程退出时立即终止，不等它跑完（适合后台任务）
    exporter = InterviewExporter("本周面试汇总", 5)
    exporter.start()
    print("主线程即将结束，daemon 导出线程（还剩约 5s）将被强制终止")
