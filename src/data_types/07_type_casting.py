"""数据类型 · 类型转换

int / float / str / bool / list / tuple / set / dict 之间互转
"""

if __name__ == "__main__":
    # str ←→ 数字
    print(int("42"), float("3.14"))
    print(int("0xff", 16))  # 带进制的字符串转整数
    # str() 给人看的文本，repr() 给程序看的"源码形式"（字符串带引号）
    print(str(12.5), repr("hello"))

    # 失败会抛异常，而不是返回 None
    # try 块放可能报错的代码；except 捕获报错，e 拿到错误详情（第 8 章细讲）
    try:
        int("abc")
    except ValueError as e:
        print("int('abc') 报错:", e)

    # 数字 ←→ 布尔
    print(bool(0), bool(-1), bool(""), bool([1, 2]))
    print(int(True) + int(False))  # 1

    # 容器之间互转：构造器 = 把类型名当函数调，list(...) / set(...) / dict(...) 都能把旧容器变成新类型
    print(list("abc"))  # ['a', 'b', 'c']
    print(tuple([1, 2, 3]))  # noqa: C409
    print(set([1, 1, 2, 3]))  # noqa: C405 顺手去重
    print(list({1: "a", 2: "b"}))  # 只取键
    print(dict([("a", 1), ("b", 2)]))  # noqa: C406 二元组列表转 dict

    # list(str) 会把字符串拆成单字符；[line] 是手造一个只装整个字符串的列表
    line = "interview-2024"
    print(list(line)[:3], [line])

    # None 与空值（第 2 章见过：None 表示"没有值"）
    print(type(None), bool(None))

    # 实用场景：逗号字符串 ↔ 列表
    tags = "python,sql,docker"
    arr = tags.split(",")
    print(arr, ",".join(arr))
