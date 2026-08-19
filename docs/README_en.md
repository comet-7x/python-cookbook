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

New to Python / uv? Start with the [Install & Run guide](../src/getting_started/02_install_and_run.md).

```bash
# 0. Clone and install dev dependencies (currently just ruff)
git clone https://github.com/comet-7x/python-cookbook.git && cd python-cookbook
uv sync --dev

# 1. Run an example: <chapter>/<NN>_<topic>.py
uv run python src/getting_started/04_variables.py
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
> line to the standard-library tour; the advanced concurrency chapter follows.
> Every example is self-contained and runnable.

#### 1. Getting Started [`src/getting_started/`](../src/getting_started/)

| # | File | Topic / what you'll learn |
| - | ---- | ------------------------- |
| 01 | [`01_python_intro.md`](../src/getting_started/01_python_intro.md) | What is Python: uses and why it's chosen |
| 02 | [`02_install_and_run.md`](../src/getting_started/02_install_and_run.md) | Install & run: set up Python/uv, run the first example, how to read this repo |
| 03 | [`03_python_syntax.md`](../src/getting_started/03_python_syntax.md) | Basic syntax: how code runs, indentation, comments |
| 04 | [`04_variables.py`](../src/getting_started/04_variables.py) | Variables: naming rules, assignment, inspecting types |

#### 2. Operators [`src/operators/`](../src/operators/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_arithmetic.py`](../src/operators/01_arithmetic.py) | Arithmetic `+ - * / // % **`  |
| 02 | [`02_bitwise.py`](../src/operators/02_bitwise.py) | Bitwise `& \| ^ >> << ~`  |
| 03 | [`03_assignment.py`](../src/operators/03_assignment.py) | Assignment `= += -= /= //= ...`  |
| 04 | [`04_comparison.py`](../src/operators/04_comparison.py) | Comparison `== != > < >= <=`  |
| 05 | [`05_logical.py`](../src/operators/05_logical.py) | Logical `and or not`  |
| 06 | [`06_identity.py`](../src/operators/06_identity.py) | Identity `is is not`  |
| 07 | [`07_membership.py`](../src/operators/07_membership.py) | Membership `in not in`  |

#### 3. Data Types [`src/data_types/`](../src/data_types/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_numbers.py`](../src/data_types/01_numbers.py) | Numbers: int/float/bool, bases, complex  |
| 02 | [`02_strings.py`](../src/data_types/02_strings.py) | Strings: slicing, formatting, common methods  |
| 03 | [`03_lists.py`](../src/data_types/03_lists.py) | Lists: indexing, slicing, methods, comprehensions  |
| 04 | [`04_tuples.py`](../src/data_types/04_tuples.py) | Tuples: immutable sequences, unpacking  |
| 05 | [`05_sets.py`](../src/data_types/05_sets.py) | Sets: dedup, union/intersection/difference, set comprehensions  |
| 06 | [`06_dictionaries.py`](../src/data_types/06_dictionaries.py) | Dictionaries: keys/values, access, iteration, comprehensions  |
| 07 | [`07_type_casting.py`](../src/data_types/07_type_casting.py) | Type casting  |

#### 4. Control Flow [`src/control_flow/`](../src/control_flow/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_if.py`](../src/control_flow/01_if.py) | The `if` statement  |
| 02 | [`02_for.py`](../src/control_flow/02_for.py) | The `for` statement and `range()`  |
| 03 | [`03_while.py`](../src/control_flow/03_while.py) | The `while` statement  |
| 04 | [`04_try.py`](../src/control_flow/04_try.py) | Basic `try` handling  |
| 05 | [`05_break.py`](../src/control_flow/05_break.py) | `break`  |
| 06 | [`06_continue.py`](../src/control_flow/06_continue.py) | `continue`  |

#### 5. Functions [`src/functions/`](../src/functions/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_definition.py`](../src/functions/01_definition.py) | Definition: `def` and `return`  |
| 02 | [`02_scopes.py`](../src/functions/02_scopes.py) | Scopes: LEGB, `global` / `nonlocal`  |
| 03 | [`03_default_arguments.py`](../src/functions/03_default_arguments.py) | Default arguments & the mutable-default pitfall  |
| 04 | [`04_keyword_arguments.py`](../src/functions/04_keyword_arguments.py) | Keyword arguments  |
| 05 | [`05_arbitrary_arguments.py`](../src/functions/05_arbitrary_arguments.py) | `*args` / `**kwargs`  |
| 06 | [`06_unpacking_arguments.py`](../src/functions/06_unpacking_arguments.py) | Unpacking with `*` / `**` at the call site  |
| 07 | [`07_lambda_expressions.py`](../src/functions/07_lambda_expressions.py) | Lambda expressions  |
| 08 | [`08_docstrings.py`](../src/functions/08_docstrings.py) | Docstrings  |
| 09 | [`09_annotations.py`](../src/functions/09_annotations.py) | Type annotations  |
| 10 | [`10_decorators.py`](../src/functions/10_decorators.py) | Decorators: function wrappers and the `@` syntax  |

#### 6. Classes [`src/classes/`](../src/classes/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_definition.py`](../src/classes/01_definition.py) | Class definition: `class`  |
| 02 | [`02_class_objects.py`](../src/classes/02_class_objects.py) | Class objects & class attributes  |
| 03 | [`03_instance_objects.py`](../src/classes/03_instance_objects.py) | Instance objects & `__init__`  |
| 04 | [`04_method_objects.py`](../src/classes/04_method_objects.py) | Method objects  |
| 05 | [`05_class_and_instance_variables.py`](../src/classes/05_class_and_instance_variables.py) | Class attributes vs instance attributes  |
| 06 | [`06_inheritance.py`](../src/classes/06_inheritance.py) | Inheritance & `super()`  |
| 07 | [`07_multiple_inheritance.py`](../src/classes/07_multiple_inheritance.py) | Multiple inheritance & the MRO  |

#### 7. Modules [`src/modules/`](../src/modules/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_modules.py`](../src/modules/01_modules.py) | Modules: `import` (uses the `fibonacci_module.py` sample) |
| 02 | [`02_packages.py`](../src/modules/02_packages.py) | Packages: `__init__.py` (uses the `sound_package/` sample) |

#### 8. Exceptions [`src/exceptions/`](../src/exceptions/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_handling.py`](../src/exceptions/01_handling.py) | Handling: `try/except/else/finally`  |
| 02 | [`02_raising.py`](../src/exceptions/02_raising.py) | Raising: `raise` and custom exceptions  |

#### 9. Files [`src/files/`](../src/files/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_reading_writing.py`](../src/files/01_reading_writing.py) | Reading & writing: `with` (uses the `candidates.txt` sample) |
| 02 | [`02_file_methods.py`](../src/files/02_file_methods.py) | File object methods: read/write/seek  |

#### 10. Additions [`src/additions/`](../src/additions/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_pass.py`](../src/additions/01_pass.py) | The `pass` statement  |
| 02 | [`02_generators.py`](../src/additions/02_generators.py) | Generators: `yield` and lazy evaluation  |

#### 11. Standard Libraries [`src/standard_libraries/`](../src/standard_libraries/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_json.py`](../src/standard_libraries/01_json.py) | `json` serialization  |
| 02 | [`02_glob.py`](../src/standard_libraries/02_glob.py) | `glob` file wildcards (uses the `glob_files/` samples) |
| 03 | [`03_re.py`](../src/standard_libraries/03_re.py) | `re` regular expressions  |
| 04 | [`04_math.py`](../src/standard_libraries/04_math.py) | `math` / `random` / `statistics`  |
| 05 | [`05_datetime.py`](../src/standard_libraries/05_datetime.py) | `datetime`  |
| 06 | [`06_zlib.py`](../src/standard_libraries/06_zlib.py) | `zlib` compression  |

#### 12. User Input [`src/user_input/`](../src/user_input/)

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01_input.py`](../src/user_input/01_input.py) | Terminal input via `input()`  |

### Part II — Advanced: Concurrency & Multiprocessing

#### Threads [`src/multithreading_and_multiprocessing/threading/`](../src/multithreading_and_multiprocessing/threading/)

| # | File | Topic / what you'll learn |
| - | ---- | ------------------------- |
| 01 | [`01_thread_basics.py`](../src/multithreading_and_multiprocessing/threading/01_thread_basics.py) | Two ways to create threads (target function / subclassing `Thread`), `start` vs `run`, `join`, `is_alive`, `daemon`, thread naming |
| 02 | [`02_race_condition.py`](../src/multithreading_and_multiprocessing/threading/02_race_condition.py) | A concrete race: why `+= 1` is not atomic; lost updates unlocked vs correct with a lock |
| 03 | [`03_lock.py`](../src/multithreading_and_multiprocessing/threading/03_lock.py) | `Lock` mutual exclusion: `with` style vs `acquire`/`try`/`finally` style, side by side |
| 04 | [`04_rlock.py`](../src/multithreading_and_multiprocessing/threading/04_rlock.py) | `RLock` re-entrant lock: acquiring while held does not deadlock; the re-entry counter and release semantics |
| 05 | [`05_semaphore.py`](../src/multithreading_and_multiprocessing/threading/05_semaphore.py) | `Semaphore` throttling: limiting concurrent access to a finite resource (e.g. a lobby that seats 2) |
| 06 | [`06_event.py`](../src/multithreading_and_multiprocessing/threading/06_event.py) | `Event` signaling: one broadcast that wakes many waiters |
| 07 | [`07_condition.py`](../src/multithreading_and_multiprocessing/threading/07_condition.py) | `Condition` variables: `wait`/`notify_all`, spurious wakeups, and why slow work must happen outside the lock |
| 08 | [`08_thread_local.py`](../src/multithreading_and_multiprocessing/threading/08_thread_local.py) | `threading.local`: per-thread storage so threads never clobber each other's state |

#### Processes [`src/multithreading_and_multiprocessing/processing/`](../src/multithreading_and_multiprocessing/processing/)

| # | File | Topic / what you'll learn |
| - | ---- | ------------------------- |
| 01 | [`01_process_basics.py`](../src/multithreading_and_multiprocessing/processing/01_process_basics.py) | Creating processes, `start`/`join`/`is_alive`/`exitcode`/`daemon`; why workers must be top-level functions under `spawn` |
| 02 | [`02_memory_isolation.py`](../src/multithreading_and_multiprocessing/processing/02_memory_isolation.py) | Proving processes are isolated; returning results across processes via a `Queue` + sentinel ending |
| 03 | [`03_shared_value.py`](../src/multithreading_and_multiprocessing/processing/03_shared_value.py) | `Value` shared scalar with three locking strategies: none / built-in `get_lock()` / external `Lock` |
| 04 | [`04_shared_array.py`](../src/multithreading_and_multiprocessing/processing/04_shared_array.py) | `Array` shared buffer: single-element access is atomic, compound ops need a lock, range partitioning needs none |
| 05 | [`05_queue_ipc.py`](../src/multithreading_and_multiprocessing/processing/05_queue_ipc.py) | Queue & Pipe inter-process communication; the pass-shared-objects-by-argument rule |
| 06 | [`06_manager.py`](../src/multithreading_and_multiprocessing/processing/06_manager.py) | `Manager` proxy containers: sharing dict/list/namespace, how it works, and where it's overkill |
| 07 | [`07_pool_executor.py`](../src/multithreading_and_multiprocessing/processing/07_pool_executor.py) | `ThreadPoolExecutor` vs `ProcessPoolExecutor`: picking the right pool for I/O-bound vs CPU-bound work, with measured timings |
| 08 | [`08_process_signals.py`](../src/multithreading_and_multiprocessing/processing/08_process_signals.py) | `terminate`, the three `exitcode` states (0 / positive / negative), and reaping with `join(timeout)` |
| 09 | [`09_actor_basic.py`](../src/multithreading_and_multiprocessing/processing/09_actor_basic.py) | Actor pattern (basic): single-writer state, batched messages to cut IPC overhead |
| 10 | [`10_actor_robust.py`](../src/multithreading_and_multiprocessing/processing/10_actor_robust.py) | Actor pattern (robust): application-level crash reporting + OS-level hard-crash monitoring, a three-tier template |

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
