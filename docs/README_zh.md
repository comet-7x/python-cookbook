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

没装过 Python / uv？先读 [第 1 章导读](../src/getting_started/README.md)（安装步骤在其 `01_install_and_run.md`）。

```bash
# 0. 克隆并安装开发依赖（当前仅 ruff）
git clone https://github.com/comet-7x/python-cookbook.git && cd python-cookbook
uv sync --dev

# 1. 运行示例：<章节目录>/<编号>_<主题>.py
uv run python src/getting_started/03_variables.py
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

> 以下 12 个章节为**基础语法**，从入门到标准库逐层递进；高级并发见下。
> 每章都有一份 `README.md` 导读（本章讲什么、按什么顺序读、每个文件学什么）——
> 点「导读」列即达。**逐文件清单只维护在各章 README 里**（单一数据源），本表只给入口。

| #  | 章节 | 这一章 | 导读 |
| -- | ---- | ------ | ---- |
| 1  | [入门](../src/getting_started/) | 是什么 → 搭环境 → 跑通第一个脚本 → 第一组变量 | [README](../src/getting_started/README.md) |
| 2  | [运算符](../src/operators/) | 算术 / 位 / 赋值 / 比较 / 逻辑 / 身份 / 成员，七大类运算符 | [README](../src/operators/README.md) |
| 3  | [数据类型](../src/data_types/) | 数字、字符串、列表、元组、集合、字典、类型转换 | [README](../src/data_types/README.md) |
| 4  | [控制流](../src/control_flow/) | if / for / while / try 与 break、continue | [README](../src/control_flow/README.md) |
| 5  | [函数](../src/functions/) | 定义、作用域、参数、lambda、docstring、注解、装饰器 | [README](../src/functions/README.md) |
| 6  | [类](../src/classes/) | 对象、类/实例属性、方法、继承、多重继承与 MRO | [README](../src/classes/README.md) |
| 7  | [模块](../src/modules/) | import 如何找文件、模块缓存、包与 `__init__.py` | [README](../src/modules/README.md) |
| 8  | [异常](../src/exceptions/) | try/except/else/finally、raise 与自定义异常 | [README](../src/exceptions/README.md) |
| 9  | [文件](../src/files/) | 读写文件、with、文件对象方法与 seek/tell | [README](../src/files/README.md) |
| 10 | [补充](../src/additions/) | pass 占位、生成器与惰性求值 | [README](../src/additions/README.md) |
| 11 | [标准库速览](../src/standard_libraries/) | json / glob / re / math / datetime / zlib | [README](../src/standard_libraries/README.md) |
| 12 | [用户输入](../src/user_input/) | 终端 input()、getpass、EOFError | [README](../src/user_input/README.md) |

### 第二部分：高级主题——并发与多进程

| 主题 | 这一章 | 导读 |
| ---- | ------ | ---- |
| [线程 / Threading](../src/multithreading_and_multiprocessing/threading/) | 创建线程、数据竞争、Lock / RLock / Semaphore / Event / Condition / local | [README](../src/multithreading_and_multiprocessing/threading/README.md) |
| [进程 / Processing](../src/multithreading_and_multiprocessing/processing/) | 内存隔离、共享对象、IPC、进程池、Actor（基础 + 容错） | [README](../src/multithreading_and_multiprocessing/processing/README.md) |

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
