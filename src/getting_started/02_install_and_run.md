# 安装与运行（上手指南）

按顺序做完这一步，你就能在本仓库跑起第一个示例。

## 1. 安装 Python（3.10+，仓库基于 3.12 编写）

- **macOS**：`brew install python`
- **Windows**：到 <https://python.org/downloads/> 下载安装器，**勾选 "Add python.exe to PATH"**
- **Linux**：`sudo apt install python3`（发行版自带即可）

验证：

```bash
python --version   # Python 3.x（Windows 上可能是 py 或 python3）
```

## 2. 安装 uv（本仓库的包/运行管理工具）

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows（PowerShell）
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

装完重开终端。它的作用：管理虚拟环境 + 安装依赖 + 保证用对版本的 Python 运行代码。

## 3. 克隆并初始化

```bash
git clone https://github.com/comet-7x/python-cookbook.git
cd python-cookbook
uv sync --dev        # 创建 .venv 并安装开发依赖（当前仅 ruff）
```

## 4. 跑第一个示例

```bash
uv run python src/getting_started/04_variables.py
```

看到输出就说明环境通了。之后运行任何示例都是这个套路：
`uv run python src/<章节目录>/<编号>.py`。

## 5. 本仓库怎么读

- 所有示例在 `src/` 下，**12 个章节目录从基础到进阶**，目录内按 `NN_` 编号
  即学习顺序，按编号从小到大读即可。
- 每个 `.py` 都能独立运行，自带 `if __name__ == "__main__":` 入口，
  直接跑就会打印演示输出——边跑边对照注释学习。
- 每章开头的 `.md`（如有）是该章的说明文档，先读文档再跑代码。
- 进阶的并发章节在 `src/multithreading_and_multiprocessing/`，
  建议先读完 12 个基础章节再进入。

## 常用命令

| 命令 | 作用 |
| --- | --- |
| `uv run python src/<章>/<文件>.py` | 运行某个示例 |
| `uv run ruff check --fix .` | 代码检查 + 自动修复 |
| `uv run ruff format .` | 统一格式化 |
| `uv sync --dev` | 依赖有变动时重新安装 |

## 常见问题

- **`uv: command not found`** → 装完 uv 后需要重开终端，或手动把安装路径加进 PATH。
- **`No virtual environment found`** → 在仓库根目录先执行一次 `uv sync --dev`。
- **Windows 上 `python` 打不开商店** → 用 `py -3` 代替；或先配置好 PATH。
- **示例报 SyntaxError** → 检查 Python 版本是否 3.10+（`python --version`）。
