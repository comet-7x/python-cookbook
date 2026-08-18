"""函数 · lambda 表达式

匿名函数：一行、单表达式，适合"用完即弃"的小函数
"""


def main() -> None:
    # 基本形态：lambda 参数: 表达式
    add = lambda a, b: a + b  # noqa: E731 故意演示赋值形态
    print(add(2, 3))

    # 最典型的场景：作为另一个函数的一次性参数
    candidates = [
        {"name": "张三", "score": 88},
        {"name": "李四", "score": 95},
        {"name": "王五", "score": 76},
    ]

    # 按分数排序（lambda 提供"取哪个字段"的规则）
    by_score = sorted(candidates, key=lambda c: c["score"])
    print([c["name"] for c in by_score])

    # 筛选
    passed = list(filter(lambda c: c["score"] >= 85, candidates))
    print([c["name"] for c in passed])

    # map 批量映射
    mapped = list(map(lambda c: c["name"] + "-" + str(c["score"]), candidates))  # noqa: C417 故意演示 map
    print(mapped)

    # lambda 没有副作用、没有多语句；要 if/多行就老老实实写 def
    # 可读性取舍：复杂逻辑一律 def，lambda 只留给"一个表达式能说完"的场景


if __name__ == "__main__":
    main()
