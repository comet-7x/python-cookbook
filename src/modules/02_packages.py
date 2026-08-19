"""模块 · 包

包 = 含 __init__.py 的目录，用层级路径 import 子模块
普通 import 找的是同名 .py 文件；包 import 找的是"文件夹 + __init__.py"，
所以能用 a.b.c 点路径往里钻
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
