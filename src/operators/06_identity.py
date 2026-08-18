"""运算符 · 身份运算

is / is not
"""

if __name__ == "__main__":
    a = [1, 2, 3]
    b = [1, 2, 3]

    # == 比较"值是否相等"，is 比较"是不是同一个对象（同一块内存）"
    print(f"{a == b}, {a is b}")  # True False

    # 判空统一用 is None（PEP 8），不要写 == None
    value = None
    print(value is None)

    # 小整数缓存在 [-5, 256]，同一字面量 is 比较会"意外为真"，但不要依赖：
    x, y = 256, 256
    big_x, big_y = 257, 257
    print(f"256 is 256 → {x is y},  257 is 257 → {big_x is big_y}")  # True False

    # 字符串驻留（interning）也不可靠（如从输入读入的字符串通常不驻留）
    s1 = "面试"
    s2 = "面" + "试"
    print(f"字面量驻留: {s1 is s2}")  # 通常 True，但这是实现细节，别当规则用
