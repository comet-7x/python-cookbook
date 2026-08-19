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
- **场景化叙事**：契合业务语境的示例（尤其是并发部分）统一使用「面试系统」场景
  （候选人、面试官、考察进程、调度中心、HR 主进程）；纯语法点（位运算、类型转换等）
  使用中性数据，不强行套场景。
- **对照式教学**：能形成对比的知识（加锁 vs 不加锁、线程池 vs 进程池、基础 Actor vs
  容错 Actor）尽量在同一文件内并列运行，直观呈现差异与真实数据。
- **中英对照**：每份文档均提供中文与英文版本。

## 环境要求

- Python **3.12+**
- [uv](https://docs.astral.sh/uv/) 包与项目管理器

> **平台注意**：并发示例在 `macOS` / `Windows`（默认 `spawn` 启动方式）与 `Linux`
> （默认 `fork`）上均编写与验证。spawn 下子进程通过 pickle 通信，要求 worker 函数必须
> 定义在模块顶层、共享对象（Queue/Value/Array/Lock/Pipe）必须在主进程创建后经 `args`
> 传入——代码中均有注释提示。

## 快速开始

没装过 Python / uv？先读 [安装与运行指南](../src/getting_started/02_install_and_run.md)。

```bash
# 0. 克隆并安装开发依赖（当前仅 ruff）
git clone https://github.com/comet-7x/python-cookbook.git && cd python-cookbook
uv sync --dev

# 1. 运行示例：<章节目录>/<编号>_<主题>.py
uv run python src/getting_started/04_variables.py
uv run python src/data_types/03_lists.py
uv run python src/functions/10_decorators.py
uv run python src/multithreading_and_multiprocessing/threading/01_thread_basics.py
uv run python src/multithreading_and_multiprocessing/processing/07_pool_executor.py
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
├── src/                         # 全部教学示例（按章节建目录）
│   ├── getting_started/         # 1. 入门
│   ├── operators/               # 2. 运算符
│   ├── data_types/              # 3. 数据类型
│   ├── control_flow/            # 4. 控制流
│   ├── functions/               # 5. 函数
│   ├── classes/                 # 6. 类
│   ├── modules/                 # 7. 模块（含 fibonacci_module / sound_package 示例模块）
│   ├── exceptions/              # 8. 异常
│   ├── files/                   # 9. 文件（含示例数据文件）
│   ├── additions/               # 10. 补充
│   ├── standard_libraries/      # 11. 标准库速览（含 glob_files 示例文件）
│   ├── user_input/              # 12. 用户输入
│   └── multithreading_and_multiprocessing/   # 高级主题：并发与多进程
│       ├── threading/           # 线程教学（8 个示例）
│       └── processing/          # 进程教学（10 个示例）
└── temp/                        # 本地临时试验（已 gitignore，不进入版本库）
```

## 教学路线

### 第一部分：基础语法（12 章）

> 以下 12 个章节为**基础语法**，从入门到标准库逐层递进；高级并发部分见下一章。每个示例独立可运行。

#### 1. 入门 [`src/getting_started/`](../src/getting_started/)

| 编号 | 文件 | 主题 / 你将学到 |
| ---- | ---- | -------------- |
| 01 | [`01_python_intro.md`](../src/getting_started/01_python_intro.md) | 什么是 Python：用途与选型理由 |
| 02 | [`02_install_and_run.md`](../src/getting_started/02_install_and_run.md) | 安装与运行：装 Python/uv、跑第一个示例、本仓库怎么读 |
| 03 | [`03_python_syntax.md`](../src/getting_started/03_python_syntax.md) | 基本语法：执行方式、缩进、注释 |
| 04 | [`04_variables.py`](../src/getting_started/04_variables.py) | 变量：命名规则、赋值、类型查看 |

#### 2. 运算符 [`src/operators/`](../src/operators/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_arithmetic.py`](../src/operators/01_arithmetic.py) | 算术 `+ - * / // % **` |
| 02 | [`02_bitwise.py`](../src/operators/02_bitwise.py) | 位运算 `& \| ^ >> << ~` |
| 03 | [`03_assignment.py`](../src/operators/03_assignment.py) | 赋值 `= += -= /= //= ...` |
| 04 | [`04_comparison.py`](../src/operators/04_comparison.py) | 比较 `== != > < >= <=` |
| 05 | [`05_logical.py`](../src/operators/05_logical.py) | 逻辑 `and or not` |
| 06 | [`06_identity.py`](../src/operators/06_identity.py) | 身份 `is is not` |
| 07 | [`07_membership.py`](../src/operators/07_membership.py) | 成员 `in not in` |

#### 3. 数据类型 [`src/data_types/`](../src/data_types/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_numbers.py`](../src/data_types/01_numbers.py) | 数字：int/float/bool、进制、复数 |
| 02 | [`02_strings.py`](../src/data_types/02_strings.py) | 字符串：切片、格式化、常用方法 |
| 03 | [`03_lists.py`](../src/data_types/03_lists.py) | 列表：索引、切片、方法、列表推导式 |
| 04 | [`04_tuples.py`](../src/data_types/04_tuples.py) | 元组：不可变序列、解包 |
| 05 | [`05_sets.py`](../src/data_types/05_sets.py) | 集合：去重、交并差、集合推导式 |
| 06 | [`06_dictionaries.py`](../src/data_types/06_dictionaries.py) | 字典：键值、取值、遍历、推导式 |
| 07 | [`07_type_casting.py`](../src/data_types/07_type_casting.py) | 类型转换 |

#### 4. 控制流 [`src/control_flow/`](../src/control_flow/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_if.py`](../src/control_flow/01_if.py) | if 分支 |
| 02 | [`02_for.py`](../src/control_flow/02_for.py) | for 与 `range()` |
| 03 | [`03_while.py`](../src/control_flow/03_while.py) | while 循环 |
| 04 | [`04_try.py`](../src/control_flow/04_try.py) | try 基础捕获 |
| 05 | [`05_break.py`](../src/control_flow/05_break.py) | break 跳出 |
| 06 | [`06_continue.py`](../src/control_flow/06_continue.py) | continue 跳过 |

#### 5. 函数 [`src/functions/`](../src/functions/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_definition.py`](../src/functions/01_definition.py) | 函数定义：`def` 与 `return` |
| 02 | [`02_scopes.py`](../src/functions/02_scopes.py) | 作用域：LEGB、`global` / `nonlocal` |
| 03 | [`03_default_arguments.py`](../src/functions/03_default_arguments.py) | 默认参数与可变默认值陷阱 |
| 04 | [`04_keyword_arguments.py`](../src/functions/04_keyword_arguments.py) | 关键字参数 |
| 05 | [`05_arbitrary_arguments.py`](../src/functions/05_arbitrary_arguments.py) | `*args` / `**kwargs` |
| 06 | [`06_unpacking_arguments.py`](../src/functions/06_unpacking_arguments.py) | 调用时解包 `*` / `**` |
| 07 | [`07_lambda_expressions.py`](../src/functions/07_lambda_expressions.py) | lambda 匿名函数 |
| 08 | [`08_docstrings.py`](../src/functions/08_docstrings.py) | 文档字符串 |
| 09 | [`09_annotations.py`](../src/functions/09_annotations.py) | 类型注解 |
| 10 | [`10_decorators.py`](../src/functions/10_decorators.py) | 装饰器：包装函数与 `@` 语法 |

#### 6. 类 [`src/classes/`](../src/classes/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_definition.py`](../src/classes/01_definition.py) | 类定义：`class` |
| 02 | [`02_class_objects.py`](../src/classes/02_class_objects.py) | 类对象与类属性 |
| 03 | [`03_instance_objects.py`](../src/classes/03_instance_objects.py) | 实例对象与 `__init__` |
| 04 | [`04_method_objects.py`](../src/classes/04_method_objects.py) | 方法对象 |
| 05 | [`05_class_and_instance_variables.py`](../src/classes/05_class_and_instance_variables.py) | 类变量 vs 实例变量 |
| 06 | [`06_inheritance.py`](../src/classes/06_inheritance.py) | 继承与 `super()` |
| 07 | [`07_multiple_inheritance.py`](../src/classes/07_multiple_inheritance.py) | 多重继承与 MRO |

#### 7. 模块 [`src/modules/`](../src/modules/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_modules.py`](../src/modules/01_modules.py) | 模块：`import`（含 `fibonacci_module.py` 示例） |
| 02 | [`02_packages.py`](../src/modules/02_packages.py) | 包：`__init__.py`（含 `sound_package/` 示例包） |

#### 8. 异常 [`src/exceptions/`](../src/exceptions/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_handling.py`](../src/exceptions/01_handling.py) | 处理异常：`try/except/else/finally` |
| 02 | [`02_raising.py`](../src/exceptions/02_raising.py) | 抛出异常：`raise` 与自定义异常 |

#### 9. 文件 [`src/files/`](../src/files/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_reading_writing.py`](../src/files/01_reading_writing.py) | 读写文件：`with`（含 `candidates.txt` 示例数据） |
| 02 | [`02_file_methods.py`](../src/files/02_file_methods.py) | 文件对象方法：read/write/seek |

#### 10. 补充 [`src/additions/`](../src/additions/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_pass.py`](../src/additions/01_pass.py) | `pass` 占位语句 |
| 02 | [`02_generators.py`](../src/additions/02_generators.py) | 生成器：`yield` 与惰性求值 |

#### 11. 标准库速览 [`src/standard_libraries/`](../src/standard_libraries/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_json.py`](../src/standard_libraries/01_json.py) | `json` 序列化 |
| 02 | [`02_glob.py`](../src/standard_libraries/02_glob.py) | `glob` 文件通配（含 `glob_files/` 示例） |
| 03 | [`03_re.py`](../src/standard_libraries/03_re.py) | `re` 正则表达式 |
| 04 | [`04_math.py`](../src/standard_libraries/04_math.py) | `math` / `random` / `statistics` |
| 05 | [`05_datetime.py`](../src/standard_libraries/05_datetime.py) | `datetime` 日期时间 |
| 06 | [`06_zlib.py`](../src/standard_libraries/06_zlib.py) | `zlib` 数据压缩 |

#### 12. 用户输入 [`src/user_input/`](../src/user_input/)

| 编号 | 文件 | 主题 |
| ---- | ---- | ---- |
| 01 | [`01_input.py`](../src/user_input/01_input.py) | 终端输入 `input()` |

### 第二部分：高级主题——并发与多进程

#### 线程 [`src/multithreading_and_multiprocessing/threading/`](../src/multithreading_and_multiprocessing/threading/)

| 编号 | 文件 | 主题 / 你将学到 |
| ---- | ---- | -------------- |
| 01 | [`01_thread_basics.py`](../src/multithreading_and_multiprocessing/threading/01_thread_basics.py) | 创建线程的两种方式（传函数 / 继承 Thread）、start vs run、join、is_alive、daemon、线程命名 |
| 02 | [`02_race_condition.py`](../src/multithreading_and_multiprocessing/threading/02_race_condition.py) | 数据竞争实锤：为何 `+= 1` 不是原子操作、无锁丢更新 vs 加锁正确 |
| 03 | [`03_lock.py`](../src/multithreading_and_multiprocessing/threading/03_lock.py) | Lock 互斥：with 写法与 acquire/try/finally 写法对照 |
| 04 | [`04_rlock.py`](../src/multithreading_and_multiprocessing/threading/04_rlock.py) | RLock 可重入锁：持锁再获取不死锁、重入计数与释放规则 |
| 05 | [`05_semaphore.py`](../src/multithreading_and_multiprocessing/threading/05_semaphore.py) | Semaphore 信号量：资源数量限流（如大厅只容 2 人） |
| 06 | [`06_event.py`](../src/multithreading_and_multiprocessing/threading/06_event.py) | Event 事件：一信号多唤醒的广播协作 |
| 07 | [`07_condition.py`](../src/multithreading_and_multiprocessing/threading/07_condition.py) | Condition 条件变量：wait/notify_all、假唤醒、耗时操作为何必须在锁外 |
| 08 | [`08_thread_local.py`](../src/multithreading_and_multiprocessing/threading/08_thread_local.py) | threading.local：线程本地存储，线程间互不串号 |

#### 进程 [`src/multithreading_and_multiprocessing/processing/`](../src/multithreading_and_multiprocessing/processing/)

| 编号 | 文件 | 主题 / 你将学到 |
| ---- | ---- | -------------- |
| 01 | [`01_process_basics.py`](../src/multithreading_and_multiprocessing/processing/01_process_basics.py) | 创建进程 / start / join / is_alive / exitcode / daemon、spawn 下 worker 必须顶层函数 |
| 02 | [`02_memory_isolation.py`](../src/multithreading_and_multiprocessing/processing/02_memory_isolation.py) | 进程内存隔离实证、用 Queue 跨进程回传结果、哨兵值收尾 |
| 03 | [`03_shared_value.py`](../src/multithreading_and_multiprocessing/processing/03_shared_value.py) | Value 共享标量：三种加锁写法（无锁 / 内置 get_lock / 外部 Lock）对照 |
| 04 | [`04_shared_array.py`](../src/multithreading_and_multiprocessing/processing/04_shared_array.py) | Array 共享数组：单元素读写原子性、复合操作必须加锁、区间分片零锁 |
| 05 | [`05_queue_ipc.py`](../src/multithreading_and_multiprocessing/processing/05_queue_ipc.py) | Queue / Pipe 进程间通信、共享对象传参规范 |
| 06 | [`06_manager.py`](../src/multithreading_and_multiprocessing/processing/06_manager.py) | Manager 代理容器：共享 dict / list / namespace、原理与适用边界 |
| 07 | [`07_pool_executor.py`](../src/multithreading_and_multiprocessing/processing/07_pool_executor.py) | ThreadPoolExecutor vs ProcessPoolExecutor：I/O 密集 vs CPU 密集的选择与实测数据 |
| 08 | [`08_process_signals.py`](../src/multithreading_and_multiprocessing/processing/08_process_signals.py) | terminate / exitcode 三态（0 / 正 / 负）/ join(timeout) 超时回收 |
| 09 | [`09_actor_basic.py`](../src/multithreading_and_multiprocessing/processing/09_actor_basic.py) | Actor 模式（基础版）：状态归一更新、消息批处理削减 IPC |
| 10 | [`10_actor_robust.py`](../src/multithreading_and_multiprocessing/processing/10_actor_robust.py) | Actor 模式（容错版）：应用层异常上报 + 主进程 OS 层硬崩溃监控的三层结构 |

## 常用命令

| 命令 | 说明 |
| ---- | ---- |
| `uv sync --dev` | 安装开发依赖（当前仅 ruff） |
| `uv run ruff check --fix .` | 代码检查 + 自动修复 |
| `uv run ruff format .` | 格式化（line-length 100，适配中文注释） |
| `uv run ruff format --check .` | 仅检查格式是否合规（CI 用） |

提交前请确保 `uv run ruff check` 与 `uv run ruff format --check` 均通过。

## 代码与注释规范

- **编号即教学顺序**、**一个文件一个主题**、**场景化叙事（契合处才用）**、
  **对照式教学**（详见 [AGENTS.md](../AGENTS.md)）。
- **注释风格**：删掉无信息的，但保留学习者需要的。注释的第一读者是零基础、单独读
  这一个文件的人——预期输出（`# 255`）、逐符号语义（`# 交集 {张三}`）、对照锚点、
  隐藏行为与坑都要留。写完先自问：「零基础的人只读这一个文件，删掉它我会卡住吗？」
  会 → 留；拿不准 → 留。

## 版本说明

- 当前版本：**高级主题（并发与多进程）** 与 **基础语法 12 章** 均已完成，
  每个示例正文已填充并可独立运行。
- 示例仅依赖标准库，Python 3.12 运行环境。
