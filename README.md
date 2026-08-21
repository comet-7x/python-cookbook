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

> 每章的 `README.md` 是该章的**导读**：讲什么、按什么顺序读、每个文件学什么。
> 点「导读」列进入；逐文件清单只维护在各章 README 里（单一数据源）。
> Each chapter's `README.md` is its **overview**. Click **Overview** to enter; the
> per-file list lives only in that chapter's README (single source of truth).

### 基础语法 / Basic Syntax（12 chapters）

| #  | 章节 / Chapter                  | 导读 / Overview |
| -- | ------------------------------- | --------------- |
| 1  | 入门 / Getting Started          | [README](src/getting_started/README.md) |
| 2  | 运算符 / Operators              | [README](src/operators/README.md) |
| 3  | 数据类型 / Data Types           | [README](src/data_types/README.md) |
| 4  | 控制流 / Control Flow           | [README](src/control_flow/README.md) |
| 5  | 函数 / Functions                | [README](src/functions/README.md) |
| 6  | 类 / Classes                    | [README](src/classes/README.md) |
| 7  | 模块 / Modules                  | [README](src/modules/README.md) |
| 8  | 异常 / Exceptions               | [README](src/exceptions/README.md) |
| 9  | 文件 / Files                    | [README](src/files/README.md) |
| 10 | 补充 / Additions                | [README](src/additions/README.md) |
| 11 | 标准库速览 / Standard Libraries | [README](src/standard_libraries/README.md) |
| 12 | 用户输入 / User Input           | [README](src/user_input/README.md) |

### 高级主题 / Advanced Topics

| 主题 / Topic     | 导读 / Overview |
| ---------------- | --------------- |
| 线程 / Threads   | [README](src/multithreading_and_multiprocessing/threading/README.md) |
| 进程 / Processes | [README](src/multithreading_and_multiprocessing/processing/README.md) |

> 各章节目录内文件以 `NN_主题.py` 编号，按编号顺序阅读即可由浅入深。
> Files in each chapter are numbered `NN_topic.py` — read them in order.

## 快速开始 / Quick Start

> 每个章节目录都有一个 `README.md` 导读——进章先读它。没装过 Python / uv？
> 先读 [第 1 章导读](src/getting_started/README.md) /
> Each chapter has a `README.md` overview — read it before the files. New to Python/uv?
> Start with the [Chapter 1 overview](src/getting_started/README.md).

```bash
# 克隆并安装依赖 / Clone & install dev dependencies
git clone https://github.com/comet-7x/python-cookbook.git && cd python-cookbook
uv sync --dev

# 运行示例（src/<章节目录>/<编号>）/ Run examples
uv run python src/getting_started/03_variables.py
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
