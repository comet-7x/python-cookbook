"""进程 · Manager

多进程共享 dict/list：代理 + 服务器进程，适合低频小数据，高频场景慢。

学习目标
  1. 能说出 Manager 的工作原理：真实数据存在哪个进程里，
     其他进程拿到的对象是什么，一次 schedule[x] 读写走了几步通信
  2. 能解释为什么"各分组写不同 key"才安全，写同一 key
     就必须 manager.Lock() 了（get+set 是两步操作）
  3. 能预判第 3 节"最终计数"可能小于进程数，并解释原因
     （Manager 共享的是对象，不是进程安全的计数器）
  4. 能说出 with Manager() as manager 退出 with 时会发生什么，
     以及 Manager 相比 Value/Array 慢在哪个环节（管道通信 vs 直接内存访问）
"""

import os
import time
from multiprocessing import Manager, Process

# Manager：把 dict/list/namespace 这类对象共享给多进程
# 原理：Manager 起一个服务器进程持有真实数据，其他进程经代理对象远程操作（管道通信）
# 代价：每次读写都跨进程通信，远慢于直接内存访问
#       仅适合「数据小、读写少」的配置/状态共享，不适合高频累加


# 1. 共享 dict：排班表，各分组进程给面试官累加当天场次
def register_interviewer(schedule: "dict", group_id: int, interviewer_names: list):
    for name in interviewer_names:
        schedule[name] = schedule.get(name, 0) + 1
        # get+set 是两步操作，并发写同一 key 不安全
        # 这里各分组写不同 key 才安全；真实场景需加 manager.Lock()
        time.sleep(0.02)


# 2. 共享 list：面试流程事件日志，多个进程往同一条日志追加
def append_event(event_log: "list", worker_id: int):
    for i in range(3):
        event_log.append(f"[考察进程{worker_id}] 候选人第 {i} 轮考察完成")
    time.sleep(0.05)  # 制造一点交错，让多进程日志顺序混在一起


# 3. 共享 namespace：像对象一样用属性访问，适合共享一份配置
def bump_shared_config(ns):
    if not hasattr(ns, "daily_interview_count"):
        ns.daily_interview_count = 0
    ns.daily_interview_count += 1
    print(f"  [进程 {os.getpid()}] 累加后 daily_interview_count = {ns.daily_interview_count}")


if __name__ == "__main__":
    print(f"HR 主进程 PID: {os.getpid()}")

    # 创建 Manager：每次都是「一次性」的本地管理器，用 with 管理生命周期
    # 退出 with 时服务器进程会被终止
    with Manager() as manager:
        # ---------- 1. 共享 dict（排班表） ----------
        print("\n=== 1. 共享 dict：面试官排班表 ===")
        schedule = manager.dict()
        groups = {
            "上午组": ["陈面试官", "刘面试官"],
            "下午组": ["赵面试官", "钱面试官", "孙面试官"],
            "晚间组": ["王面试官"],
        }
        procs = [
            Process(target=register_interviewer, args=(schedule, gid, names))
            for gid, names in groups.items()
        ]
        for p in procs:
            p.start()
        for p in procs:
            p.join()
        # 主进程读取代理里的最终数据（.items() 等是远程调用）
        print(f"  主进程看到排班表: {dict(schedule)}")

        # ---------- 2. 共享 list（事件日志） ----------
        print("\n=== 2. 共享 list：面试流程事件日志 ===")
        event_log = manager.list()
        procs = [Process(target=append_event, args=(event_log, i)) for i in range(1, 4)]
        for p in procs:
            p.start()
        for p in procs:
            p.join()
        print(f"  主进程看到 {len(event_log)} 条日志，前 3 条:")
        for line in list(event_log)[:3]:
            print(f"    {line}")

        # ---------- 3. 共享 namespace（共享配置） ----------
        print("\n=== 3. 共享 namespace：共享的当日面试计数 ===")
        config = manager.Namespace()
        procs = [Process(target=bump_shared_config, args=(config,)) for _ in range(3)]
        for p in procs:
            p.start()
        for p in procs:
            p.join()
        # 说明：三个进程并发 ns.count += 1 同样存在竞争（读-改-写不是原子的），
        # 最终值可能小于 3，这恰好提醒我们 Manager 共享的是对象，不是进程安全的计数器
        print(f"  主进程读到最终计数 = {config.daily_interview_count}（可能 < 3，因为并发竞争）")

    print("\nwith 块结束，Manager 服务器进程已自动终止")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——排班表里会有几个不同的面试官名字？
#    事件日志最终会有几条？第 3 节"最终计数"一定是 3 吗？对照核对。
# Q2（破坏）：把 L90 的 `for _ in range(3)` 改成 `for _ in range(30)` 再跑：
#    "最终计数"还等于进程数吗？每次运行都一样吗？为什么？
# Q3（连接）：Manager 每次读写都跨进程通信，高频场景慢。
#    要高频并发地干重活，07_pool_executor.py 的进程池是更合适的工具。
