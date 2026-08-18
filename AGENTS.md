# python-cookbook

Python 学习项目，按主题拆解、由浅入深地演示 Python 的**基础语法**与**高级语法**。
每个示例都是独立可运行的 `.py` 脚本，配合中文注释边跑边学。

## 目录结构

```
# 基础语法：src/ 下 12 个章节目录（NN_主题.py 编号）
src/getting_started/            1. 入门
src/operators/                  2. 运算符
src/data_types/                 3. 数据类型
src/control_flow/               4. 控制流
src/functions/                  5. 函数
src/classes/                    6. 类
src/modules/                    7. 模块（含 fibonacci_module / sound_package 示例模块）
src/exceptions/                 8. 异常
src/files/                      9. 文件（含示例数据文件）
src/additions/                  10. 补充
src/standard_libraries/         11. 标准库速览（含 glob_files 示例文件）
src/user_input/                 12. 用户输入

# 高级主题
src/multithreading_and_multiprocessing/      并发与多进程（高级主题）
├── threading/    线程：从创建基础到同步原语（Lock/RLock/Condition/...）
└── processing/   进程：内存隔离 / 共享对象 / IPC / 进程池 / Actor 模式
```

> 顶层 `temp/` 仅用于临时试验，不纳入正式示例。

## 代码组织约定

- **编号即教学顺序**：文件名以 `NN_主题.py` 命名，`NN` 决定讲解先后，
  读者按编号顺序阅读即可形成递进（如 `threading/01_thread_basics.py` → `07_condition.py`）。
- **一个文件一个主题**：每个脚本聚焦一个知识点，自带 `if __name__ == "__main__":` 演示入口。
- **场景化叙事**：契合业务语境的示例（尤其并发部分）统一使用一套贴合业务的人物/场景
  （「面试系统」：候选人、面试官、考察进程、调度中心、HR 主进程）；纯语法点（位运算、
  类型转换等）用中性数据，不强行套场景，让抽象概念有画面、便于记忆。
- **对照式教学**：能形成对比的知识（如「加锁 vs 不加锁」「线程池 vs 进程池」）
  尽量放在同一文件内并列运行，让读者直观看到差异与数据。

## 注释风格（重要）

**简洁、高效，只解释「为什么」，不解释「是什么」。**

- **删掉显而易见的**：代码本身能表达的不要再注释。
  反例：`# 导入 time 模块` / `# 定义一个变量` 。
- **只保留有信息量的**：解释非直觉的行为、隐藏的坑、设计取舍、平台差异。
  正例：`# 面试是耗时操作，必须在锁外执行，否则 Condition 退化成普通锁` 。
- **每条注释尽量一行说清**：超过一行说明该拆逻辑或该改用函数名/变量名表达。
  确需成段说明时，用 `# ====` 分隔区块标题、控制块说明，而不是长行。
- **行内注释 ≤ 1 句**；文件/函数顶部允许 2~3 行的区块说明。
- 注释解释的是行为与设计意图，不复述代码、不写流水账。

> 新增或修改代码时，写完先自问：「这条注释删掉，读者会误解吗？」不会删，会留。

## 常用命令

```bash
uv sync --dev              # 安装开发依赖（当前仅 ruff）
uv run ruff check --fix .  # 代码检查 + 自动修复
uv run ruff format .       # 格式化（line-length 100，适配中文注释）
```

改动代码后，提交前请确保 `ruff check` 与 `ruff format --check` 均通过。
