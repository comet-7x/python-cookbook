"""函数 · lambda 表达式

匿名函数：一行、单表达式，适合"用完即弃"的小函数

学习目标
  1. 能把 `lambda a, b: a + b` 改写成等价的 def 版本，并说出
     lambda 允许写多少条语句（只能一个……）
  2. 能预测 `sorted(candidates, key=lambda c: c["score"])` 之后的
     名字顺序，并说出 key 参数到底把什么"交给"了 sorted
  3. 能解释 filter 与 map 各自对列表做了什么（留下 vs 变换），
     以及为什么 filter 的结果要先套 list() 才能打印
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
    # sorted(..., key=...) 按 key 指定的值排序（内置函数工具箱，第 11 章细讲）
    by_score = sorted(candidates, key=lambda c: c["score"])
    print([c["name"] for c in by_score])

    # 筛选
    # filter 留下条件为真的元素，返回可迭代对象，用 list() 变列表
    passed = list(filter(lambda c: c["score"] >= 85, candidates))
    print([c["name"] for c in passed])

    # map 批量映射
    # map 把每个元素都套一遍这个表达式
    mapped = list(map(lambda c: c["name"] + "-" + str(c["score"]), candidates))  # noqa: C417 故意演示 map
    print(mapped)

    # lambda 没有副作用、没有多语句；要 if/多行就老老实实写 def
    # 可读性取舍：复杂逻辑一律 def，lambda 只留给"一个表达式能说完"的场景


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：sorted 的输出 ['王五', '张三', '李四'] 是按什么排出来的？
#    key=lambda c: c["score"] 这句里，sorted 实际拿"哪个东西"在比大小？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L18 的 `add(2, 3)` 改成 `add(2)` —— 报什么错？lambda 声明了几个参数？
#    b. 把 L29 的 `key=lambda c: c["score"]` 整个删掉（sorted(candidates)）——
#       报 TypeError: '<' not supported between instances of 'dict' and 'dict'，
#       这说明字典之间为什么不能直接比大小？
# Q3（连接）：lambda 只是"匿名的小函数"，函数该有的东西它基本都有——
#    但它的 __doc__ 是什么？functions/08_docstrings.py 会验证：None。
