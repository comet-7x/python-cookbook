"""数据类型 · 数字

int / float / bool / complex，进制表示

学习目标
  1. 应能回答：为什么 0.1 + 0.2 不等于 0.3？精度敏感的场景该用什么比较？
  2. 能说出 True == 1 意味着什么，并解释 1 + True 为什么是 2
  3. 能解释浮点运算里 0.0 * inf 为什么是 nan，以及 nan == nan 为什么是 False
  4. 能把 0xFF、0o17、0b1101 各自对应的十进制值口算出来
"""

# 从标准库 math 模块导入 isclose（判断浮点是否近似相等），import 引入现成代码（第 7 章细讲）
from math import isclose

if __name__ == "__main__":
    # 数字分整数、浮点、复数三类
    n = 1_000_000  # 数字千分位下划线只是可写性增强，不影响值
    total_budget = 9_999_999_999  # 任意位数的整数都能精确表示
    rate = 0.1

    print(f"{n:,} bytes")

    # 浮点数在计算机里按二进制存，0.1 这种十进制小数存不精确，所以 0.1+0.2 会多出尾巴
    print(0.1 + 0.2)  # 0.30000000000000004
    print(0.1 + 0.2 == 0.3)  # False
    print(isclose(0.1 + 0.2, 0.3))  # True
    # 注意：浮点数不要直接 == 比较，金额/精度敏感场景用 isclose 或先 round
    print(f"{rate:.2%}")  # 10.00%

    # 整数 + 浮点数，结果按"更宽"的类型 float 存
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

    # inf=正无穷，nan="不是一个数"；Python 里 1/0 直接报错，inf 只能手动造
    inf = float("inf")
    print(10 * inf)  # inf
    print(0.0 * inf)  # nan
    print(float("nan") == float("nan"))  # False：nan 不与任何人比较相等（含自己）

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 0.1 + 0.2 打印的完整数字（带尾巴）是多少吗？
#    1 + True 又会打印 1 还是 2？回上面输出找答案核对。
# Q2（破坏）：把 L21 的 print(f"{n:,} bytes") 改成 print(n) 再跑一次，
#    第一行从 "1,000,000 bytes" 变成几？带逗号与不带逗号的差别在哪？
# Q3（连接）：这里的 if/else 还没出场，但"值决定行为"已现形——
#    07 之后 control_flow/01_if.py 的主角正是 if，bool(0) 会怎么分流？
