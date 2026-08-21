# Python Cookbook (English)

**A hands-on teaching reference for Python — basic & advanced syntax.**

> This is the English main document. The Chinese version is at [README_zh.md](./README_zh.md),
> and a short bilingual entry point lives in the [root README](../README.md).

---

## About

This project is a **Python learning manual**: each topic is broken down into a small,
self-contained, runnable `.py` script that covers exactly one concept. Reading the files
in numeric order builds a progressively deeper understanding. Design principles:

- **Numbered teaching order**: files are named `NN_topic.py`; the prefix dictates the
  reading sequence.
- **One file, one topic**: every script ships with an
  `if __name__ == "__main__":` demo so it can be run standalone.
- **Story-driven narrative**: examples that fit a business context (especially the
  concurrency chapters) share one scenario — an *interview system* (candidates, interviewers,
  assessment workers, a dispatch center, and an HR main process). Pure-syntax topics
  (bitwise ops, type casting, etc.) use neutral data rather than forcing a narrative.
- **Side-by-side comparisons**: contrasting concepts (locked vs unlocked, thread pool vs
  process pool, basic vs robust Actor) are run in the same file so you see the differences
  and the real numbers.
- **Bilingual**: documentation is provided in both Chinese and English.

## Environment

- Python **3.12+**
- [uv](https://docs.astral.sh/uv/) as the package & project manager

> **Platform note**: the concurrency examples are written and verified on `macOS` /
> `Windows` (default `spawn` start method) and `Linux` (default `fork`). Under `spawn` a
> child process is communicated with via pickle, so worker functions must be defined at
> module top level and shared objects (Queue/Value/Array/Lock/Pipe) must be created in the
> parent and passed in via `args` — the code calls this out in comments.

## Quick Start

New to Python / uv? Start with the [Chapter 1 overview](../src/getting_started/README.md)
(install steps live in its `01_install_and_run.md`).

```bash
# 0. Clone and install dev dependencies (currently just ruff)
git clone https://github.com/comet-7x/python-cookbook.git && cd python-cookbook
uv sync --dev

# 1. Run an example: <chapter>/<NN>_<topic>.py
uv run python src/getting_started/03_variables.py
uv run python src/data_types/03_lists.py
uv run python src/functions/10_decorators.py
uv run python src/multithreading_and_multiprocessing/threading/01_thread_basics.py
uv run python src/multithreading_and_multiprocessing/processing/07_pool_executor.py
```

## Repository Layout

```
python-cookbook/
├── README.md                    # Bilingual entry point
├── AGENTS.md                    # Project & code conventions (for AI helpers & contributors)
├── pyproject.toml               # Project & ruff configuration
├── docs/
│   ├── README_zh.md             # Chinese main document
│   └── README_en.md             # English main document (this file)
├── src/                         # All teaching examples (one directory per chapter)
│   ├── getting_started/         # 1. Getting Started
│   ├── operators/               # 2. Operators
│   ├── data_types/              # 3. Data Types
│   ├── control_flow/            # 4. Control Flow
│   ├── functions/               # 5. Functions
│   ├── classes/                 # 6. Classes
│   ├── modules/                 # 7. Modules (fibonacci_module / sound_package samples)
│   ├── exceptions/              # 8. Exceptions
│   ├── files/                   # 9. Files (sample data files)
│   ├── additions/               # 10. Additions
│   ├── standard_libraries/      # 11. Standard Libraries (glob_files samples)
│   ├── user_input/              # 12. User Input
│   └── multithreading_and_multiprocessing/   # Advanced: concurrency & multiprocessing
│       ├── threading/           # Threading lessons (8 examples)
│       └── processing/          # Multiprocessing lessons (10 examples)
└── temp/                        # Local scratch area (gitignored, not versioned)
```

## Curriculum

### Part I — Basic Syntax (12 chapters)

> The 12 chapters below cover **basic syntax**, progressing from the very first
> line to the standard-library tour; the advanced concurrency follows.
> Every chapter has a `README.md` overview (what the chapter covers, reading
> order, what each file teaches) — click the **Overview** link to enter.
> The **per-file list lives only in each chapter's README** (single source of
> truth); this table is just the map.

| #  | Chapter | In this chapter | Overview |
| -- | ------- | --------------- | -------- |
| 1  | [Getting Started](../src/getting_started/) | What Python is → install → run the first script → first variables | [README](../src/getting_started/README.md) |
| 2  | [Operators](../src/operators/) | Arithmetic / bitwise / assignment / comparison / logical / identity / membership | [README](../src/operators/README.md) |
| 3  | [Data Types](../src/data_types/) | Numbers, strings, lists, tuples, sets, dictionaries, type casting | [README](../src/data_types/README.md) |
| 4  | [Control Flow](../src/control_flow/) | if / for / while / try, plus break & continue | [README](../src/control_flow/README.md) |
| 5  | [Functions](../src/functions/) | Definition, scopes, arguments, lambda, docstrings, annotations, decorators | [README](../src/functions/README.md) |
| 6  | [Classes](../src/classes/) | Objects, class/instance attributes, methods, inheritance, multiple inheritance & MRO | [README](../src/classes/README.md) |
| 7  | [Modules](../src/modules/) | How `import` finds files, module caching, packages & `__init__.py` | [README](../src/modules/README.md) |
| 8  | [Exceptions](../src/exceptions/) | `try/except/else/finally`, `raise` & custom exceptions | [README](../src/exceptions/README.md) |
| 9  | [Files](../src/files/) | Reading & writing, `with`, file-object methods & seek/tell | [README](../src/files/README.md) |
| 10 | [Additions](../src/additions/) | `pass` placeholder, generators & lazy evaluation | [README](../src/additions/README.md) |
| 11 | [Standard Libraries](../src/standard_libraries/) | json / glob / re / math / datetime / zlib | [README](../src/standard_libraries/README.md) |
| 12 | [User Input](../src/user_input/) | Terminal `input()`, `getpass`, `EOFError` | [README](../src/user_input/README.md) |

### Part II — Advanced: Concurrency & Multiprocessing

| Topic | In this chapter | Overview |
| ----- | --------------- | -------- |
| [Threads / Threading](../src/multithreading_and_multiprocessing/threading/) | Creating threads, data races, `Lock` / `RLock` / `Semaphore` / `Event` / `Condition` / `local` | [README](../src/multithreading_and_multiprocessing/threading/README.md) |
| [Processes / Processing](../src/multithreading_and_multiprocessing/processing/) | Memory isolation, shared objects, IPC, process pools, Actor (basic + robust) | [README](../src/multithreading_and_multiprocessing/processing/README.md) |

## Common Commands

| Command | Description |
| ------- | ----------- |
| `uv sync --dev` | Install dev dependencies (currently just ruff) |
| `uv run ruff check --fix .` | Lint + auto-fix |
| `uv run ruff format .` | Format code (line-length 100, tuned for comments) |
| `uv run ruff format --check .` | Check formatting only (CI) |

Make sure both `uv run ruff check` and `uv run ruff format --check` pass before committing.

## Code & Comment Conventions

- **Numbered teaching order**, **one file one topic**, **story-driven (where it fits)**,
  **side-by-side comparisons** (full rules in [AGENTS.md](../AGENTS.md)).
- **Comment style**: drop the noise, keep what learners need. The primary reader is a
  zero-basis person reading this one file alone — expected output (`# 255`), per-symbol
  semantics (`# intersection {张三}`), comparison anchors, and hidden gotchas all stay.
  Before deleting, ask: "would I get stuck if I deleted this?" If yes, keep it;
  when in doubt, keep it.

## Status

- Current release: both the **advanced topics (concurrency & multiprocessing)** and all
  **12 basic-syntax chapters** are complete, with every example filled in and runnable.
- Examples use only the standard library and run on Python 3.12.
