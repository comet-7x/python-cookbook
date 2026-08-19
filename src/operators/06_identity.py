"""运算符 · 身份运算

is / is not
"""

if __name__ == "__main__":
    # [...] 是列表（第 3 章细讲），这里只当“内容相同的两个容器”
    a = [1, 2, 3]
    b = [1, 2, 3]

    # == 比较"值是否相等"，is 比较"是不是同一个对象（同一块内存）"
    print(f"{a == b}, {a is b}")  # True False

    # None 表示“没有值”，Python 里唯一的空值占位符；“判空”就是判断是不是 None
    # 判空统一用 is None（官方风格指南 PEP 8 的约定），不要写 == None
    value = None
    print(value is None)

    # Python 在内存里预先造好了 -5~256 的整数，两个同值的变量指向同一个对象，所以 is 为 True；
    # 这是实现细节，别依赖
    x, y = 256, 256
    big_x, big_y = int("257"), int("257")
    print(f"256 is 256 → {x is y},  257 is 257 → {big_x is big_y}")  # True False

    # 解释器有时会复用内容相同的字符串对象（内部优化）；所以 is 的结果说不上准，字符串比较一律用 ==
    s1 = "面试"
    s2 = "面" + "试"
    print(f"字面量驻留: {s1 is s2}")  # 通常 True，但这是实现细节，别当规则用
