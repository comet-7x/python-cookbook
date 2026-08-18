"""数据类型 · 元组

不可变序列、解包、与列表的互转
"""

if __name__ == "__main__":
    location = ("杭州", "西湖区")
    print(location[0])  # 可索引、可切片
    print(location[1:2])

    # 不可变：无 append/setitem，只能整体换
    # location[0] = "上海"  # TypeError

    # 解包：个数必须匹配
    city, district = location
    print(f"{city}/{district}")
    # location 解包成 2 个名字；多一个都报错

    # 交换用元组解包最简洁
    a, b = 1, 2
    a, b = b, a
    print(a, b)

    # 单元素元组必须加逗号，否则是括号表达式
    print(int, type((1,)))  # <class 'int'> <class 'tuple'>

    # 典型用法：作为函数返回值打包多个结果
    def parse_line(line: str) -> tuple[str, int, str]:
        name, score, dept = line.split("-")
        return name, int(score), dept

    print(parse_line("张三-88-后端"))

    # 与列表互转（不可变结构适合做 dict 的键、set 的元素）
    key = (1, 2)
    print({key: "ok"})
    print(list(location), tuple([1, 2, 3]))  # noqa: C409 列表与元组互转
