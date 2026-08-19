# Python Cookbook

**Python 基础语法与高级语法教学示例** · A Python syntax cookbook (basic & advanced)

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-lightgrey?style=flat-square" alt="license: MIT" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.12%2B-3776AB?style=flat-square" alt="python: 3.12+" /></a>
</p>

按主题拆解 · 由浅入深 · 独立可运行 · 场景化叙事（面试系统）
Topic-based · Progressive · Self-contained · Story-driven

---

## 📚 完整文档 / Full Documentation

- **中文版**：<a href="docs/README_zh.md">README_zh.md</a>
- **English**：<a href="docs/README_en.md">README_en.md</a>

## 章节总览 / Overview

所有教学示例统一放在 `src/` 下，每个章节一个顶层目录。

### 基础语法 / Basic Syntax（12 chapters）

| #  | 章节 / Chapter                  | 目录 / Path                 |
| -- | ------------------------------- | --------------------------- |
| 1  | 入门 / Getting Started          | [`src/getting_started/`](src/getting_started/)    |
| 2  | 运算符 / Operators              | [`src/operators/`](src/operators/)          |
| 3  | 数据类型 / Data Types           | [`src/data_types/`](src/data_types/)         |
| 4  | 控制流 / Control Flow           | [`src/control_flow/`](src/control_flow/)       |
| 5  | 函数 / Functions                | [`src/functions/`](src/functions/)          |
| 6  | 类 / Classes                    | [`src/classes/`](src/classes/)            |
| 7  | 模块 / Modules                  | [`src/modules/`](src/modules/)            |
| 8  | 异常 / Exceptions               | [`src/exceptions/`](src/exceptions/)         |
| 9  | 文件 / Files                    | [`src/files/`](src/files/)              |
| 10 | 补充 / Additions                | [`src/additions/`](src/additions/)          |
| 11 | 标准库速览 / Standard Libraries | [`src/standard_libraries/`](src/standard_libraries/) |
| 12 | 用户输入 / User Input           | [`src/user_input/`](src/user_input/)         |

### 高级主题 / Advanced Topics

| 主题 / Topic     | 目录 / Path                                            | 内容 / Contents                                                          |
| ---------------- | ------------------------------------------------------ | ------------------------------------------------------------------------ |
| 线程 / Threads   | [`src/multithreading_and_multiprocessing/threading/`](src/multithreading_and_multiprocessing/threading/)  | 创建 → 数据竞争 → Lock / RLock / Semaphore / Event / Condition / local |
| 进程 / Processes | [`src/multithreading_and_multiprocessing/processing/`](src/multithreading_and_multiprocessing/processing/) | 内存隔离 → 共享对象 / IPC / 进程池 / 信号 → Actor（基础 + 容错）       |

> 各章节目录内文件以 `NN_主题.py` 编号，按编号顺序阅读即可由浅入深。
> Files in each chapter are numbered `NN_topic.py` — read them in order.

## 快速开始 / Quick Start

> 没装过 Python / uv？先读 [安装与运行指南](src/getting_started/02_install_and_run.md) /
> New to Python/uv? Start with the [Install & Run guide](src/getting_started/02_install_and_run.md).

```bash
# 克隆并安装依赖 / Clone & install dev dependencies
git clone https://github.com/comet-7x/python-cookbook.git && cd python-cookbook
uv sync --dev

# 运行示例（src/<章节目录>/<编号>）/ Run examples
uv run python src/getting_started/04_variables.py
uv run python src/data_types/03_lists.py
uv run python src/functions/10_decorators.py
uv run python src/multithreading_and_multiprocessing/threading/01_thread_basics.py
```

## 常用命令 / Common Commands

| 命令 / Command                | 说明 / Description                             |
| ----------------------------- | ---------------------------------------------- |
| `uv sync --dev`             | 安装开发依赖 / Install dev dependencies (ruff) |
| `uv run ruff check --fix .` | 代码检查 + 自动修复 / Lint + auto-fix          |
| `uv run ruff format .`      | 格式化 / Format code                           |

---

> **注释风格 / Comment style**: 删掉无信息的，保留学习者需要的；第一读者是零基础、
> 单独读本文件的人，拿不准时留。
> Drop the noise, keep what a zero-basis reader learning from this file alone needs
> — when in doubt, keep it.
