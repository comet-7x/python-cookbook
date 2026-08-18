"""线程 · Semaphore

信号量限流：等候大厅同一时刻至多 2 人，超出者阻塞等待。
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
