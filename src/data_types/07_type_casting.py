"""数据类型 · 类型转换

int / float / str / bool / list / tuple / set / dict 之间互转
"""

if __name__ == "__main__":
    # str ←→ 数字
    print(int("42"), float("3.14"))
    print(int("0xff", 16))  # 带进制的字符串转整数
    print(str(12.5), repr("hello"))

    # 失败会抛异常，而不是返回 None
    try:
        int("abc")
    except ValueError as e:
        print("int('abc') 报错:", e)

    # 数字 ←→ 布尔
    print(bool(0), bool(-1), bool(""), bool([1, 2]))
    print(int(True) + int(False))  # 1

    # 容器之间互转（下面故意用「容器字面量 -> 另一容器」的写法，展示构造器）
    print(list("abc"))  # ['a', 'b', 'c']
    print(tuple([1, 2, 3]))  # noqa: C409
    print(set([1, 1, 2, 3]))  # noqa: C405 顺手去重
    print(list({1: "a", 2: "b"}))  # 只取键
    print(dict([("a", 1), ("b", 2)]))  # noqa: C406 二元组列表转 dict

    # list(str) 会把字符串拆成单字符；想保留原值用 [s]
    line = "interview-2024"
    print(list(line)[:3], [line])

    # None 与空值
    print(type(None), bool(None))

    # 实用场景：逗号字符串 ↔ 列表
    tags = "python,sql,docker"
    arr = tags.split(",")
    print(arr, ",".join(arr))
