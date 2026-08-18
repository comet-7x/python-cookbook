# Python Cookbook（中文）

**Python 基础语法与高级语法教学示例**

> 这是项目的中文主文档。英文版见 [README_en.md](./README_en.md)，简短入口见 [根目录](../README.md)。

---

## 项目介绍

本项目是一份 **Python 学习手册**：把 Python 的基础语法与高级语法按主题拆解成一个个
独立可运行的 `.py` 脚本，每个脚本聚焦一个知识点，读者按文件编号顺序阅读即可形成由浅入深
的递进。项目特点：

- **编号即教学顺序**：文件名 `NN_主题.py`，`NN` 决定讲解先后。
- **一个文件一个主题**：脚本自带 `if __name__ == "__main__":` 演示入口，可独立运行。
- **场景化叙事**：全部示例统一使用「面试系统」业务场景（候选人、面试官、考察进程、
  调度中心、HR 主进程），让抽象概念有画面、易记忆。
- **对照式教学**：能形成对比的知识（加锁 vs 不加锁、线程池 vs 进程池、基础 Actor vs
  容错 Actor）尽量在同一文件内并列运行，直观呈现差异与真实数据。
- **中英对照**：每个知识点的代码与文档均提供中文与英文版本。

## 环境要求

- Python **3.12+**
- [uv](https://docs.astral.sh/uv/) 包与项目管理器

> **平台注意**：示例在 `macOS` / `Windows`（默认 `spawn` 启动方式）与 `Linux`（默认
> `fork`）上均编写与验证。因 spawn 下子进程通过 pickle 通信，要求 worker 函数必须定义在
> 模块顶层、共享对象（Queue/Value/Array/Lock/Pipe）必须在主进程创建后经 `args` 传入——
> 代码中均有注释提示，跨平台行为不受影响。

## 快速开始

```bash
# 1. 安装开发依赖（当前仅 ruff）
uv sync --dev

# 2. 按编号顺序运行示例
uv run python multithreading_and_multiprocessing/threading/01_thread_basics.py
uv run python multithreading_and_multiprocessing/threading/02_race_condition.py
uv run python multithreading_and_multiprocessing/processing/01_process_basics.py
uv run python multithreading_and_multiprocessing/processing/07_pool_executor.py
```

## 目录结构

```
python-cookbook/
├── README.md                    # 中英对照的项目入口
├── AGENTS.md                    # 项目与代码规范（供 AI 辅助与贡献者参考）
├── pyproject.toml               # 项目与 ruff 配置
├── docs/
│   ├── README_zh.md             # 中文主文档（本文件）
│   └── README_en.md             # English version
├── multithreading_and_multiprocessing/
│   ├── threading/               # 线程教学（8 个示例）
│   └── processing/              # 进程教学（10 个示例）
└── temp/                        # 本地临时试验（已 gitignore，不进入版本库）
```

## 教学路线

### 一、线程（threading/）

| 编号 | 文件 | 主题 / 你将学到 |
| ---- | ---- | -------------- |
| 01 | `01_thread_basics.py` | 创建线程的两种方式（传函数 / 继承 Thread）、start vs run、join、is_alive、daemon、线程命名 |
| 02 | `02_race_condition.py` | 数据竞争实锤：为何 `+= 1` 不是原子操作、无锁丢更新 vs 加锁正确 |
| 03 | `03_lock.py` | Lock 互斥：with 写法与 acquire/try/finally 写法对照 |
| 04 | `04_rlock.py` | RLock 可重入锁：持锁再获取不死锁、重入计数与释放规则 |
| 05 | `05_semaphore.py` | Semaphore 信号量：资源数量限流（如大厅只容 2 人） |
| 06 | `06_event.py` | Event 事件：一信号多唤醒的广播协作 |
| 07 | `07_condition.py` | Condition 条件变量：wait/notify_all、假唤醒、why 耗时操作必须在锁外 |
| 08 | `08_thread_local.py` | threading.local：线程本地存储，线程间互不串号 |

### 二、进程（processing/）

| 编号 | 文件 | 主题 / 你将学到 |
| ---- | ---- | -------------- |
| 01 | `01_process_basics.py` | 创建进程 / start / join / is_alive / exitcode / daemon、spawn 下 worker 必须顶层函数 |
| 02 | `02_memory_isolation.py` | 进程内存隔离实证、用 Queue 跨进程回传结果、哨兵值收尾 |
| 03 | `03_shared_value.py` | Value 共享标量：三种加锁写法（无锁 / 内置 get_lock / 外部 Lock）对照 |
| 04 | `04_shared_array.py` | Array 共享数组：单元素读写原子性、复合操作必须加锁、区间分片零锁 |
| 05 | `05_queue_ipc.py` | Queue / Pipe 进程间通信、共享对象传参规范 |
| 06 | `06_manager.py` | Manager 代理容器：共享 dict / list / namespace、原理与适用边界 |
| 07 | `07_pool_executor.py` | ThreadPoolExecutor vs ProcessPoolExecutor：I/O 密集 vs CPU 密集的选择与实测数据 |
| 08 | `08_process_signals.py` | terminate / exitcode 三态（0 / 正 / 负）/ join(timeout) 超时回收 |
| 09 | `09_actor_basic.py` | Actor 模式（基础版）：状态归一更新、消息批处理削减 IPC |
| 10 | `10_actor_robust.py` | Actor 模式（容错版）：应用层异常上报 + 主进程 OS 层硬崩溃监控的三层结构 |

## 常用命令

| 命令 | 说明 |
| ---- | ---- |
| `uv sync --dev` | 安装开发依赖（当前仅 ruff） |
| `uv run ruff check --fix .` | 代码检查 + 自动修复 |
| `uv run ruff format .` | 格式化（line-length 100，适配中文注释） |
| `uv run ruff format --check .` | 仅检查格式是否合规（CI 用） |

提交前请确保 `uv run ruff check` 与 `uv run ruff format --check` 均通过。

## 代码与注释规范

- **编号即教学顺序**、**一个文件一个主题**、**场景化叙事**、**对照式教学**（详见
  [AGENTS.md](../AGENTS.md)）。
- **注释风格**：简洁、高效，只解释「为什么」，不解释「是什么」；行内注释不超过一句。
  新增或修改代码时，写完先自问：「这条注释删掉，读者会误解吗？」不会删，会留。

## 版本说明

- 首个版本聚焦**并发与多进程**（高级主题），基础语法章节（如迭代器、生成器、装饰器、
  元类、异步等）规划中，后续将以同样的编号与场景化风格补充。
- 示例依赖仅使用标准库，Python 3.12 运行环境。
