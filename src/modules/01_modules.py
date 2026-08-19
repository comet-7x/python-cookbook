"""模块 · 模块

import 的几种形态与缓存机制

学习目标
  1. 能说出 import X 时 Python 去哪里找 X.py；为什么示例模块必须和脚本
     放同一目录
  2. 能解释 import fibonacci_module 与 import fibonacci_module as fib_module
     之后，fibonacci_module 的代码被执行了几次
  3. 能解释 sys.modules 缓存的作用：为什么再次 import 不会重跑模块顶层代码
  4. 能说出被直接运行的文件与被 import 的模块在 __name__ 上的区别
"""

# import 怎么找到文件：import X → Python 在一串搜索路径里找同名的 X.py
# （第一个路径就是脚本自己所在的目录）；找不到报 ModuleNotFoundError——
# 所以示例模块要和脚本放同一目录

# 模块 = 一个"名字收纳盒"；import 之后用 模块名.内容 取东西

# 1. 基本导入：模块名变成命名空间，用「点」访问内容
import fibonacci_module  # noqa: I001 保持 1→2→3 的教学编号顺序，不按字母重排

# 2. 只导入需要的名字（少输一点，但可能撞名）
from fibonacci_module import GOLDEN_RATIO, fib

# 3. 起别名：名字太长或想避免歧义时
import fibonacci_module as fib_module  # 与形态 1 是同一个模块，只执行一次

if __name__ == "__main__":
    print(fibonacci_module.fib(10))  # 形态 1：模块名.属性
    print(fib(10), GOLDEN_RATIO)  # 形态 2：直接用导入的名字
    print(fib_module.fib(10))  # 形态 3：别名.属性

    # 一个模块只会被真正执行一次：import 后缓存在 sys.modules，
    # 再次 import 直接复用，不会重复跑模块顶层代码
    import sys

    print("模块缓存条目:", [k for k in sys.modules if "fibonacci" in k])

    # __name__：模块自身被 import 时是模块名，被直接运行才是 "__main__"
    print(f"本文件作为主脚本运行（__name__ = {__name__}）")
    print(f"fibonacci_module 的 __name__ = {fib_module.__name__}")
    # __file__ = 该模块自己的文件路径（第 9 章会常用 Path(__file__).parent 定位同目录文件）
    print(f"fibonacci_module 的文件位置: {fib_module.__file__}")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前，fib(10) 会打印几？形态 1/2/3 三次调用 fib(10)
#    结果是否完全一样？对照输出核对。
# Q2（破坏）：在 `import sys` 之前再加一行 `import fibonacci_module`（第 3 次），
#    再跑一次，"模块缓存条目"里 fibonacci_module 出现几次？（提示：缓存复用，
#    顶层代码不会重跑；可在 fibonacci_module.py 顶层加一行 print 验证）
# Q3（连接）：本文件 import 的是单个 .py；下一节 02_packages.py 里
#    sound_package 是"文件夹 + __init__.py"，import 路径会带点往里钻。
