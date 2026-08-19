"""fibonacci 示例模块。

供 modules 章节演示 import：被导入方必须定义在模块顶层，
调用方通过 `import fibonacci_module` / `from fibonacci_module import fib` 使用。

模块顶层代码只在"第一次 import 时执行一次"（之后命中缓存），
所以这里适合放常量与纯函数，不适合放"每次都要跑"的语句。
"""

# 模块级常量：所有 import 它的地方共享同一份
# FIB_BASE 仅作"模块级常量"演示，下面 fib() 并未引用它
FIB_BASE = 1
GOLDEN_RATIO = 0.61803398875


def fib(n: int) -> int:
    """返回第 n 个斐波那契数（n 从 0 起，约定 fib(0)=0, fib(1)=1）。"""
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_sequence(count: int) -> list[int]:
    """返回前 count 个斐波那契数。"""
    return [fib(i) for i in range(count)]


if __name__ == "__main__":
    # 直接运行本文件时（__name__ == "__main__"）才执行这里的演示
    print(f"fib(20) = {fib(20)}")
    print(f"前 10 项: {fib_sequence(10)}")
    print(f"黄金比例常量 GOLDEN_RATIO = {GOLDEN_RATIO}")
