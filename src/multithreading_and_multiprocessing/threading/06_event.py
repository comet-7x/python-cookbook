"""线程 · Event

事件广播：候选人等待面试官到场的单方向信号。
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
