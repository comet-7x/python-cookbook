"""线程 · Semaphore

信号量限流：等候大厅同一时刻至多 2 人，超出者阻塞等待。

学习目标
  1. 能说出信号量与锁的关系：数字代表「同时可用名额」，Semaphore(1) 与 Lock 等价
  2. 能预判 5 人限 2 人、每人 2s 时的时间线：前 2 人同时进，第 3 人最早何时进
  3. 能解释 sleep(2) 位于 with sem: 块内时，名额被占用到哪个时刻才释放
  4. 能用一句话给出信号量的典型业务用途（限流 / 连接池 / 并发数上限）
"""

import threading
import time

sem = threading.Semaphore(2)  # 信号量 = 限流器：大厅同一时刻只容 2 人


def wait_lobby_with(person_name: str):
    with sem:
        print(f"[{person_name}] 进入等候大厅")
        time.sleep(2)
        print(f"[{person_name}] 离开等候大厅")


# acquire/try/finally 写法（与 with 等价，适合锁内代码可能抛异常的场景；此处仅展示）
def wait_lobby_try(person_name: str):
    sem.acquire()
    try:
        print(f"[{person_name}] 进入等候大厅")
        time.sleep(2)
        print(f"[{person_name}] 离开等候大厅")
    finally:
        sem.release()


if __name__ == "__main__":
    names = ["张三", "李四", "王五", "赵六", "钱七"]

    threads = [threading.Thread(target=wait_lobby_with, args=(name,)) for name in names]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("所有人等候流程结束")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：5 人限 2 人、每人 2s，运行前预测：最先打「进入」的两个名字是谁？
#    王五那行「进入」之前，输出里应该先出现哪两行「离开」？
# Q2（破坏）：把 L19 的 `with sem:` 注释掉、下方三行各缩进减一级再跑——
#    实测：5 行「进入」全部连排在最前，总耗时从约 6s 降到约 2s，
#    限流和互斥同时消失。
# Q3（连接）：信号量管"名额"，那"条件不满足就等、满足了才放行"该用什么？
#    下一站 06_event.py 的 event.wait()/set() 就是答案。
