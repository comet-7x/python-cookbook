# 高级 · 进程（Processing）

> 线程是「共享内存的并发」，进程是「隔开的并发」：每个进程有独立的内存空间，
> 父进程里改的变量，子进程根本看不见。本章先实证这种隔离（02），
> 再给出隔着内存也要共享与通信的办法：共享对象（Value / Array / Manager）、
> 消息通道（Queue / Pipe），最后进阶到线程池 vs 进程池的选择，
> 以及用 Actor 模式管理成群的进程。
> 前置：建议先读完「高级 · 线程」一章；每个文件都是独立的一课，
> **先读文档、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

按编号顺序读，01→10 从进程基础到 Actor 容错由浅入深。

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_process_basics.py](01_process_basics.py) | 创建进程、`start` / `join` / `is_alive` / `exitcode` / `daemon`，spawn 下 worker 必须是顶层函数 |
| 02 | [02_memory_isolation.py](02_memory_isolation.py) | 进程内存隔离实证、Queue 回传、哨兵收尾 |
| 03 | [03_shared_value.py](03_shared_value.py) | Value 共享标量：无锁 / 内置 `get_lock` / 外部 Lock 三种写法对照 |
| 04 | [04_shared_array.py](04_shared_array.py) | Array 共享数组：单元素原子、复合操作加锁、区间分片零锁 |
| 05 | [05_queue_ipc.py](05_queue_ipc.py) | Queue / Pipe 进程间通信、共享对象传参规范 |
| 06 | [06_manager.py](06_manager.py) | Manager 代理容器：共享 dict / list / namespace |
| 07 | [07_pool_executor.py](07_pool_executor.py) | ThreadPoolExecutor vs ProcessPoolExecutor：I/O vs CPU 的选择与实测 |
| 08 | [08_process_signals.py](08_process_signals.py) | `terminate` / `exitcode` 三态 / `join(timeout)` 超时回收 |
| 09 | [09_actor_basic.py](09_actor_basic.py) | Actor 模式（基础）：单写者状态、消息批处理削减 IPC |
| 10 | [10_actor_robust.py](10_actor_robust.py) | Actor 模式（容错）：应用层异常上报 + OS 层硬崩溃监控 |

## 本章学习目标（学完本章，你应该能…）

  1. 解释进程与线程的本质差异（内存隔离），说清 02 里子进程为什么读不到父进程改过的变量，以及数据「传进去、带回来」各靠什么机制
  2. 说出默认 spawn 平台上 worker 为什么必须是模块顶层函数（要能被 pickle），传闭包 / lambda 会报什么错
  3. 拿到一个共享需求，能在 Value / Array / Manager 三者中做正确选型，并说清各自动态下的锁与开销
  4. 解释 I/O 密集 vs CPU 密集为什么分别选线程池 / 进程池，并用 07 的实测数据说明 GIL 在这里起了什么作用
  5. 说清 Actor 模式解决什么问题（多写者抢一份状态），以及「单写者 + 消息批处理」为什么既安全又省 IPC

## 上一章 / 下一章

- 上一章：[高级 · 线程（Threading） →](../threading/README.md)
- 下一章：（这是全书最后一章）回 [根 README](../../../README.md) 复习全貌
