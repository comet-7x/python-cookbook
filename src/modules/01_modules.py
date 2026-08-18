"""模块 · 模块

import 的几种形态与缓存机制
"""

# 1. 基本导入：模块名变成命名空间，用「点」访问内容

# 3. 起别名：名字太长或想避免歧义时
import fibonacci_module as fib_module

# 2. 只导入需要的名字（少输一点，但可能撞名）
from fibonacci_module import GOLDEN_RATIO, fib

if __name__ == "__main__":
    print(fib_module.fib(10))  # 形态 1：模块名.属性
    print(fib(10), GOLDEN_RATIO)  # 形态 2：直接用导入的名字

    # 一个模块只会被真正执行一次：import 后缓存在 sys.modules，
    # 再次 import 直接复用，不会重复跑模块顶层代码
    import sys

    print("模块缓存条目:", [k for k in sys.modules if "fibonacci" in k])

    # __name__：模块自身被 import 时是模块名，被直接运行才是 "__main__"
    print(f"本文件作为主脚本运行（__name__ = {__name__}）")
    print(f"fibonacci_module 的 __name__ = {fib_module.__name__}")
    print(f"fibonacci_module 的文件位置: {fib_module.__file__}")
