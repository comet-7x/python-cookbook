# 高级 · 线程（Threading）

> 解决「CPU 之外的事」怎么并发：网络、IO、等待响应这类耗时操作，
> 让程序一边等一边干活。但共享的变量会被多个线程同时改坏——这就是本章
> 从 02 开始反复出现的「数据竞争」，也是「为什么需要锁」的由来。
> 前置：建议先读完基础 12 章；每个文件都是独立的一课，
> **先读文档、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

按编号顺序读，01→08 从基础到同步原语由浅入深。

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_thread_basics.py](01_thread_basics.py) | 创建线程两种方式（target 函数 / 继承 Thread）、`start` / `join` 生命周期、daemon 线程 |
| 02 | [02_race_condition.py](02_race_condition.py) | 数据竞争实锤：`+= 1` 不是原子操作、无锁丢更新 vs 加锁正确计数 |
| 03 | [03_lock.py](03_lock.py) | Lock 互斥锁：`with lock` 写法 vs `acquire` / `try` / `finally` 对照 |
| 04 | [04_rlock.py](04_rlock.py) | RLock 可重入锁：同一线程多次加锁不自己卡死自己 |
| 05 | [05_semaphore.py](05_semaphore.py) | Semaphore 信号量：把并发数限制在资源容量之内（限流） |
| 06 | [06_event.py](06_event.py) | Event 事件：一个信号唤醒所有等待的线程 |
| 07 | [07_condition.py](07_condition.py) | Condition 条件变量：`wait` / `notify_all`，以及耗时操作为什么必须在锁外 |
| 08 | [08_thread_local.py](08_thread_local.py) | `threading.local` 线程本地存储：每个线程一份私有变量，从根上回避共享 |

## 本章学习目标（学完本章，你应该能…）

1. 说出线程与进程的区别（共享内存），并解释 GIL 下 Python 线程适合什么场景
2. 解释 `count += 1` 为什么会在多线程下丢更新（读-改-写三步被穿插），以及锁是怎么把它变成一段不可分割的临界区
3. 能说出 Lock / RLock / Semaphore / Event / Condition 各自管什么，并给每个举一个本章里的例子
4. 解释 07 里「耗时操作为什么必须在锁外执行」，并指出 Condition 加锁做耗时操作会退化成什么
5. 读懂并改写 `01_thread_basics.py`：说清 `start` 与 `join` 各是谁在等谁，daemon 线程为什么可能"没跑完就退场"

## 上一章 / 下一章

- 上一章：[第 12 章 用户输入（基础篇完） →](../../user_input/README.md)
- 下一章：[高级 · 进程（Processing） →](../processing/README.md)
