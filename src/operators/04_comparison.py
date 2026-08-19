"""运算符 · 比较运算

== != > < >= <=
"""

if __name__ == "__main__":
    # 比较的结果是布尔值 True/False（bool），它们本身也是值，可以打印、存变量
    print(3 > 2)  # True
    print(3 >= 3)  # True
    print(
        3 == "3"
    )  # False  数字和字符串比“等不等”：直接 False，不报错；但 3 < "3" 这种比大小会报错
    print("a" < "b")  # True  字符串逐个字符比：'a' 排在 'b' 前面，类似查字典的顺序

    # 链式比较：数学写法在 Python 里真实存在
    x = 5
    print(1 < x < 10)  # True，等价于「1 < x 且 x < 10」同时成立
    print(1 <= x <= 5 >= 5)  # True，可任意串联

    # == 比较值，is 比较身份（见 06_identity.py）
    # Python 在内存里预先造好了 -5~256 的整数，两个 256 指向同一个对象，所以 is 才是 True；实现细节，别依赖
    a, b = 256, 256
    big_a, big_b = int("1000"), int("1000")
    print(f"{a == b}, {a is b}")  # True True
    print(
        f"{big_a == big_b}, {big_a is big_b}"
    )  # True False（运行时构造的两个对象就是不同的；同一文件里直接写两个相同字面量反而常常 True——实现细节，别依赖）
