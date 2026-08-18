"""线程 · Condition

条件等待/通知：面试间独占使用，notify 唤醒所有人后 while 复查保证只有一个能进入。
"""

import threading
import time

cond = threading.Condition()
room_available = False


def candidate_with(person_name: str) -> None:
    global room_available

    # 等空闲房间：while 复查条件，防「假唤醒」及多人同时被唤醒
    with cond:
        while not room_available:
            print(f"[{person_name}] 房间占用中，我休眠等待")
            cond.wait()  # 等待时自动释放锁

        room_available = False  # 先标记占用再离场，防止下一人抢先
        print(f"[{person_name}] 进入房间")

    # 面试是耗时操作，必须在锁外执行，否则 Condition 退化成普通锁
    time.sleep(1)
    print(f"[{person_name}] 面试完成，离开房间")

    # 释放房间并唤醒所有人；被唤醒者经 while 复查后仍只有一个能进
    with cond:
        room_available = True
        cond.notify_all()


def interviewer() -> None:
    global room_available
    time.sleep(1)  # demo 技巧：确保候选人已入等待（真实场景由业务流程保证）
    with cond:
        room_available = True
        print("\n面试官：房间收拾完毕，通知大家开始")
        cond.notify_all()


if __name__ == "__main__":
    names = ["张三", "李四", "王五", "赵六", "孙七"]
    threads = [threading.Thread(target=candidate_with, args=(n,)) for n in names]
    threads.append(threading.Thread(target=interviewer))

    for t in threads:
        t.start()
    for t in threads:
        t.join()
