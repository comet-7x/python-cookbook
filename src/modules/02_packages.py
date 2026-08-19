"""模块 · 包

包 = 含 __init__.py 的目录，用层级路径 import 子模块
普通 import 找的是同名 .py 文件；包 import 找的是"文件夹 + __init__.py"，
所以能用 a.b.c 点路径往里钻

学习目标
  1. 能解释 `import sound_package.formats.formatting as fmt` 时 Python
     逐层查找了什么（先找包，再找子包，最后找子模块）
  2. 能预测 to_wav("面试.mp4") 与 to_wav("a.b.c") 各返回什么字符串，
     并解释 rsplit(".", 1)[0] 在带点文件名里的作用
  3. 能解释"包门口"的 to_wav 与 fmt.to_wav 是否同一份实现
  4. 能说出 __init__.py 里 re-export 与 __all__ 各自控制什么
"""

# 直接深入到具体子模块
import sound_package.formats.formatting as fmt

# 导入整个包：执行 sound_package/__init__.py，其中已把 to_wav「提到门口」
from sound_package import __version__, to_wav
from sound_package.formats import formatting

if __name__ == "__main__":
    print(f"sound_package v{__version__}")
    print(to_wav("录音-01.mp3"))  # 包门口直接可用
    print(fmt.to_wav("面试.mp4"))  # 子模块路径访问
    print(formatting.to_wav("a.b.c"))  # 模块对象访问，三者等价

    # 包的目录结构（对应本项目 src/modules/sound_package/）：
    # sound_package/
    # ├── __init__.py              # 包的"门面"：把子模块好用的东西 re-export
    #                             # （re-export 音译"再导出"：把子模块里的名字引到包门口，
    #                              #  from 包 import to_wav 就能直接拿到）
    # ├── effects/
    # │   └── __init__.py          # 子包
    # └── formats/
    #     ├── __init__.py
    #     └── formatting.py        # 真正的实现文件

    # Python 3.3+ 允许"无 __init__.py 的目录"当包（命名空间包），
    # 但显式 __init__.py 仍是主流写法：能控制包的公开接口与初始化逻辑

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前，to_wav("面试.mp4") 和 to_wav("a.b.c") 各返回什么？
#    "a.b.c" 这种带点的文件名会被处理成 ".wav" 结尾吗？对照输出核对。
# Q2（破坏）：把 sound_package/__init__.py 里第 11 行的
#    `from sound_package.formats.formatting import to_wav` 注释掉再跑，
#    本文件 L20 的 import 会抛什么错？（提示：包"门口"不再有 to_wav 可再导出）
# Q3（连接）：本文件 from 包 import 名字失败会抛 ImportError——它也是
#    异常的一种。第 8 章 exceptions/01_handling.py 用 try/except 接住它。
