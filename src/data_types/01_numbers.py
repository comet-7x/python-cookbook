"""数据类型 · 数字

int / float / bool / complex，进制表示
"""

from math import isclose

if __name__ == "__main__":
    # 数字分整数、浮点、复数三类
    n = 1_000_000  # 数字千分位下划线只是可写性增强，不影响值
    total_budget = 9_999_999_999  # 任意位数的整数都能精确表示
    rate = 0.1

    print(f"{n:,} bytes")

    # 浮点是 IEEE 754 二进制小数，无法精确表示部分十进制小数
    print(0.1 + 0.2)  # 0.30000000000000004
    print(0.1 + 0.2 == 0.3)  # False
    print(isclose(0.1 + 0.2, 0.3))  # True，金额/精度敏感场景注意
    print(f"{rate:.2%}")  # 10.00%

    # 整数与浮点混合运算结果按宽类型（float）
    print(type(1 + 0.5))

    # True / False 是 int 的子类：True == 1, False == 0
    print(1 + True)  # 2

    # 进制字面量
    print(0xFF)  # 255
    print(0o17)  # 15
    print(0b1101)  # 13
    print(hex(255))  # 0xff
    print(oct(15))  # 0o17
    print(bin(13))  # 0b1101
    print(int("1010", 2))  # 10

    # 特殊值：inf / nan（Python 里除以 0 恒抛 ZeroDivisionError，inf 只能显式构造）
    inf = float("inf")
    print(10 * inf)  # inf
    print(0.0 * inf)  # nan
    print(float("nan") == float("nan"))  # False：nan 不与任何人比较相等（含自己）
