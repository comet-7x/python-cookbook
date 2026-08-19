"""线程 · Condition

条件等待/通知：面试间独占使用，notify 唤醒所有人后 while 复查保证只有一个能进入。

学习目标
  1. 能解释 while 复查防的是什么（对照 Q2：改成 if 后「进入房间」会怎样同时挤出来）
  2. 能说出 cond.wait() 连带的三件事：释放锁、进入等待、醒来后重新拿锁
  3. 能解释为什么 time.sleep(1)（面试本体）必须放在 with cond 锁块外
  4. 能判断：这里用 notify_all，若改用 notify(1) 输出会如何变化，各自适合什么场景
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：面试官 notify_all 一次后，运行前预测：「进入房间」的 5 行是同时
#    挤出来，还是一个接一个（夹着 4 个人重新「休眠等待」）？
# Q2（破坏）：把 L24 的 `while not room_available:` 改成 `if not room_available:`
#    再跑——实测：面试官那句「通知大家开始」之后，5 个「进入房间」直接连排，
#    独占完全失效；这正是 while 复查防的「假唤醒/多人同醒」。
# Q3（连接）：Condition 的 wait 是"放下锁去睡、醒来再抢回来"；同一把锁
#    跨"进程"时，这个机制整个失效，见 processing/03_shared_value.py。
