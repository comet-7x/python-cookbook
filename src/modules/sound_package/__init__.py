"""sound_package 包。

包 = 目录 + __init__.py，可以像模块一样被 import。
这里演示一个两级子包（effects / formats）的结构。

__init__.py 里把子包的好用函数「提到包门口」，调用方就能：
    from sound_package import to_wav
而不用关心它实际住在哪个子模块。
"""

from sound_package.formats.formatting import to_wav

# __all__ 列出"对外公开的名字"，决定 from sound_package import * 会导入哪些
__all__ = ["to_wav"]
__version__ = "0.1.0"
