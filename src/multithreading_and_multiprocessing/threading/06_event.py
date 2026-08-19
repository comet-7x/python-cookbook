"""线程 · Event

事件广播：候选人等待面试官到场的单方向信号。

学习目标
  1. 能画出信号流向：谁 set、谁 wait、set 之前 wait 的线程在做什么
  2. 能解释时间线：8 行「等待」为何都先于 8 行「收到通知」，而后者顺序为何随机
  3. 能回答「单方向」特性（set 一次永久生效、无人 clear 就一直在）适合什么场景、不适合什么
  4. 能对比 Event 与 Condition 的放行粒度：一次广播放行所有人 vs 按条件逐一放行
"""

import threading
import time

event = threading.Event()


def candidate_wait(person_name: str):
    print(f"[{person_name}] 在大厅等待面试官到场信号")
    # 阻塞，直到 event.set()
    event.wait()
    print(f"[{person_name}] 收到通知，可以开始面试流程！")


def reception_notify():
    print("前台：正在等待面试官...")
    time.sleep(3)
    print("前台：面试官已经到达！摇铃广播通知所有人！")
    event.set()


if __name__ == "__main__":
    names = ["张三", "李四", "王五", "赵六", "孙七", "周八", "吴九", "郑十"]

    threads = [threading.Thread(target=candidate_wait, args=(name,)) for name in names]
    threads.append(threading.Thread(target=reception_notify))

    for t in threads:
        t.start()

    for t in threads:
        t.join()
    print("程序结束")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：8 个候选人 + 前台共 9 个线程，运行前预测：「收到通知」这 8 行
#    的名字顺序和启动顺序（张李王赵孙周吴郑）一样吗？为什么？
# Q2（破坏）：把 L29 的 `event.set()` 注释掉再跑——实测：8 行「等待」照打，
#    前台两行照打，但 8 个候选人永远卡在 wait()，程序挂着不动，必须手动结束。
# Q3（连接）：Event 是"一声铃、放行所有人"；若要求"一次只放一个人进面试间"，
#    下一站 07_condition.py 会用 while + notify 怎么实现？
