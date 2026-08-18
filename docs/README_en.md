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
- **Story-driven narrative**: all examples share one business scenario — an
  *interview system* (candidates, interviewers, assessment workers, a dispatch center,
  and an HR main process) — so abstract concurrency ideas become concrete and memorable.
- **Side-by-side comparisons**: contrasting concepts (locked vs unlocked, thread pool vs
  process pool, basic vs robust Actor) are run in the same file so you see the differences
  and the real numbers.
- **Bilingual**: code comments and documentation come in both Chinese and English.

## Environment

- Python **3.12+**
- [uv](https://docs.astral.sh/uv/) as the package & project manager

> **Platform note**: examples are written and verified on `macOS` / `Windows` (default
> `spawn` start method) and `Linux` (default `fork`). Because under `spawn` a child process
> is communicated with via pickle, worker functions must be defined at module top level and
> shared objects (Queue/Value/Array/Lock/Pipe) must be created in the parent and passed in
> via `args` — the code calls this out in comments, and behavior is otherwise portable.

## Quick Start

```bash
# 1. Install dev dependencies (currently just ruff)
uv sync --dev

# 2. Run the examples in order
uv run python multithreading_and_multiprocessing/threading/01_thread_basics.py
uv run python multithreading_and_multiprocessing/threading/02_race_condition.py
uv run python multithreading_and_multiprocessing/processing/01_process_basics.py
uv run python multithreading_and_multiprocessing/processing/07_pool_executor.py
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
├── multithreading_and_multiprocessing/
│   ├── threading/               # Threading lessons (8 examples)
│   └── processing/              # Multiprocessing lessons (10 examples)
└── temp/                        # Local scratch area (gitignored, not versioned)
```

## Curriculum

### 1. Threads (`threading/`)

| # | File | Topic / what you'll learn |
| - | ---- | ------------------------- |
| 01 | `01_thread_basics.py` | Two ways to create threads (target function / subclassing `Thread`), `start` vs `run`, `join`, `is_alive`, `daemon`, thread naming |
| 02 | `02_race_condition.py` | A concrete race: why `+= 1` is not atomic; lost updates unlocked vs correct with a lock |
| 03 | `03_lock.py` | `Lock` mutual exclusion: `with` style vs `acquire`/`try`/`finally` style, side by side |
| 04 | `04_rlock.py` | `RLock` re-entrant lock: acquiring while held does not deadlock; the re-entry counter and release semantics |
| 05 | `05_semaphore.py` | `Semaphore` throttling: limiting concurrent access to a finite resource (e.g. a lobby that seats 2) |
| 06 | `06_event.py` | `Event` signaling: one broadcast that wakes many waiters |
| 07 | `07_condition.py` | `Condition` variables: `wait`/`notify_all`, spurious wakeups, and why slow work must happen outside the lock |
| 08 | `08_thread_local.py` | `threading.local`: per-thread storage so threads never clobber each other's state |

### 2. Processes (`processing/`)

| # | File | Topic / what you'll learn |
| - | ---- | ------------------------- |
| 01 | `01_process_basics.py` | Creating processes, `start`/`join`/`is_alive`/`exitcode`/`daemon`; why workers must be top-level functions under `spawn` |
| 02 | `02_memory_isolation.py` | Proving processes are isolated; returning results across processes via a `Queue` + sentinel ending |
| 03 | `03_shared_value.py` | `Value` shared scalar with three locking strategies: none / built-in `get_lock()` / external `Lock` |
| 04 | `04_shared_array.py` | `Array` shared buffer: single-element access is atomic, compound ops need a lock, range partitioning needs none |
| 05 | `05_queue_ipc.py` | Queue & Pipe inter-process communication; the pass-shared-objects-by-argument rule |
| 06 | `06_manager.py` | `Manager` proxy containers: sharing dict/list/namespace, how it works, and where it's overkill |
| 07 | `07_pool_executor.py` | `ThreadPoolExecutor` vs `ProcessPoolExecutor`: picking the right pool for I/O-bound vs CPU-bound work, with measured timings |
| 08 | `08_process_signals.py` | `terminate`, the three `exitcode` states (0 / positive / negative), and reaping with `join(timeout)` |
| 09 | `09_actor_basic.py` | Actor pattern (basic): single-writer state, batched messages to cut IPC overhead |
| 10 | `10_actor_robust.py` | Actor pattern (robust): application-level crash reporting + OS-level hard-crash monitoring, a three-tier template |

## Common Commands

| Command | Description |
| ------- | ----------- |
| `uv sync --dev` | Install dev dependencies (currently just ruff) |
| `uv run ruff check --fix .` | Lint + auto-fix |
| `uv run ruff format .` | Format code (line-length 100, tuned for comments) |
| `uv run ruff format --check .` | Check formatting only (CI) |

Make sure both `uv run ruff check` and `uv run ruff format --check` pass before committing.

## Code & Comment Conventions

- **Numbered teaching order**, **one file one topic**, **story-driven**, **side-by-side
  comparisons** (full rules in [AGENTS.md](../AGENTS.md)).
- **Comment style**: concise, high-signal — explain *why*, not *what*; inline comments are
  at most one sentence. Before keeping a comment, ask: "would a reader misunderstand if I
  deleted it?" If not, delete it.

## Roadmap

- This first release focuses on **concurrency & multiprocessing** (the advanced topics).
  Basic-syntax chapters (iterators, generators, decorators, metaclasses, async, etc.) are
  planned and will follow the same numbered, scenario-driven style.
- Examples use only the standard library and run on Python 3.12.
