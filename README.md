# Python Cookbook

**Python 基础语法与高级语法教学示例** · A Python syntax cookbook (basic & advanced)

按主题拆解 · 由浅入深 · 独立可运行 · 场景化叙事（面试系统）
Topic-based · Progressive · Self-contained · Story-driven

---

## :books: 完整文档 / Full Documentation

- **中文版**：<a href="docs/README_zh.md">README_zh.md</a>
- **English**：<a href="docs/README_en.md">README_en.md</a>

## 目录总览 / Overview

| 主题 / Topic | 目录 / Path | 内容 / Contents |
| ------------ | ----------- | --------------- |
| 线程 / Threads | `threading/` | 基础创建 → 数据竞争 → Lock / RLock / Semaphore / Event / Condition / local |
| 进程 / Processes | `processing/` | 内存隔离 → 共享对象 / IPC / 进程池 / 信号 → Actor 模式（基础 + 容错） |

## 快速开始 / Quick Start

```bash
# 安装依赖 / Install dev dependencies
uv sync --dev

# 按编号顺序运行示例 / Run examples in order
uv run python multithreading_and_multiprocessing/threading/01_thread_basics.py
uv run python multithreading_and_multiprocessing/processing/01_process_basics.py
```

## 常用命令 / Common Commands

| 命令 / Command | 说明 / Description |
| -------------- | ------------------ |
| `uv sync --dev` | 安装开发依赖 / Install dev dependencies (ruff) |
| `uv run ruff check --fix .` | 代码检查 + 自动修复 / Lint + auto-fix |
| `uv run ruff format .` | 格式化 / Format code |

---

> **注释风格 / Comment style**: 简洁高效，只解释「为什么」，不解释「是什么」。
> Concise & high-signal: explain *why*, not *what*.
