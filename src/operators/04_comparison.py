"""运算符 · 比较运算

== != > < >= <=
"""

if __name__ == "__main__":
    print(3 > 2)  # True
    print(3 >= 3)  # True
    print(3 == "3")  # False  跨类型比较直接 False（str 与 int 不可比会报错，== 除外）
    print("a" < "b")  # True  字符串按字典序（Unicode 码点）比较

    # 链式比较：数学写法在 Python 里真实存在
    x = 5
    print(1 < x < 10)  # True，等价于 1 < x and x < 10
    print(1 <= x <= 5 >= 5)  # True，可任意串联

    # == 比较值，is 比较身份（见 06_identity.py）
    a, b = 256, 256
    big_a, big_b = 1000, 1000
    print(f"{a == b}, {a is b}")  # True True（小整数被缓存）
    print(f"{big_a == big_b}, {big_a is big_b}")  # True False
