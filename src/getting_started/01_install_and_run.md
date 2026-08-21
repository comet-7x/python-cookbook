# 安装与运行（上手指南）

按顺序做完这一步，你就能在本仓库跑起第一个示例。

## 0. 认识终端

终端（Terminal，也叫命令行）是一个用文字和计算机对话的窗口：
输入一行、按回车，计算机就执行这一行（这一行文字叫命令）。

- **macOS 打开方式**：按 `Command + 空格` 打开聚焦搜索，输入 `终端`
  （或 `terminal`）回车，即可打开。
- 本文档里代码块（标着 bash）中的内容就是让你敲的命令，
  **`#` 后面的字是注释（给你看的提示），不要敲进去**。
- `brew`、`curl` 等命令在 macOS 上一般自带，Windows 用 PowerShell。

## 1. 安装 Python（装 3.10+ 即可，本仓库用 3.12）

- **macOS**：`brew install python`
- **Windows**：到 [https://python.org/downloads/](https://python.org/downloads/) 下载安装器，
  **勾选 "Add python.exe to PATH"**（PATH = 系统找程序的地址簿，
  勾了它你才能在任何目录直接敲 `python`）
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
简单类比：**uv 像 App Store**——帮你安装别人写好的代码（包/依赖）并管理它们的版本。

## 3. 克隆并初始化

```bash
git clone https://github.com/comet-7x/python-cookbook.git
cd python-cookbook
uv sync --dev        # 创建 .venv 并安装开发依赖（当前仅 ruff）
```

- `git clone` = 从代码托管网站下载整个项目（git 是代码版本管理工具）。
  **如果你是用浏览器直接下载 zip 包解压的，可跳过 git，直接 `cd` 进解压的目录即可。**
- `uv sync --dev` 会创建 `.venv` 目录：虚拟环境 = 本项目的独立工具间，
  装的东西不污染系统里的 Python，删掉目录即干净卸载。

## 4. 跑第一个示例

```bash
uv run python src/getting_started/03_variables.py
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

| 命令                                 | 作用                 |
| ------------------------------------ | -------------------- |
| `uv run python src/<章>/<文件>.py` | 运行某个示例         |
| `uv run ruff check --fix .`        | 代码检查 + 自动修复  |
| `uv run ruff format .`             | 统一格式化           |
| `uv sync --dev`                    | 依赖有变动时重新安装 |

## 常见问题

- **`uv: command not found`**（找不到 uv 命令）→ 装完 uv 后需要重开终端，
  或手动把安装路径加进 PATH（系统找程序的地址簿，见第 1 节）。
- **`No virtual environment found`**（没找到虚拟环境）→
  在仓库根目录（就是放着 `pyproject.toml` 的那个目录）先执行一次 `uv sync --dev`。
- **Windows 上 `python` 打不开商店** → 用 `py -3` 代替；或先配置好 PATH。
- **示例报 SyntaxError**（语法错误）→ 检查 Python 版本是否 3.10+（`python --version`）。

### 运行后思考（3 题，2 分钟）

1. **Q1（预测）**：按第 1、4 节敲完命令后，预测一下：`python --version`
   会打印什么格式（文档只给了 `Python 3.x` 的提示）？
   `uv run python src/getting_started/03_variables.py` 的第一行输出是什么？
   跑完核对，和你想的一致吗？
2. **Q2（破坏）**：在仓库根目录敲
   `uv run python src/getting_started/04_variables.py`（本仓库该目录下只有
   01~03，没有 04）再跑一次，终端报什么错？错误信息里哪个词最有用？
3. **Q3（连接）**：第 4 节的套路 `uv run python src/<章节目录>/<编号>.py`
   后面每个文件都要用；下一篇 02_python_syntax.md 开始讲怎么“读”代码，
   会专门解释 `if __name__ == "__main__":`——也就是 03 文件最末那个写法。
