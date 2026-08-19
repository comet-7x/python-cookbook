"""数据类型 · 元组

不可变序列、解包、与列表的互转

学习目标
  1. 应能回答：a, b = b, a 交换两数时，背后发生了什么（提示：先造了个什么）？
  2. 能解释为什么 (1) 是 int 而 (1,) 是 tuple，逗号到底起了什么作用
  3. 能说出元组不可变，为什么却适合做 dict 的键、set 的元素
  4. 能解释 def 返回 name, int(score), dept 为什么得到的是元组
"""

if __name__ == "__main__":
    location = ("杭州", "西湖区")
    print(location[0])  # 可索引、可切片
    print(location[1:2])

    # 不可变：无 append/setitem，只能整体换
    # location[0] = "上海"  # TypeError（若取消注释运行会报 TypeError；此处只示意）

    # 解包：个数必须匹配
    city, district = location
    print(f"{city}/{district}")
    # location 解包成 2 个名字；多一个都报错

    # 交换用元组解包最简洁
    a, b = 1, 2
    a, b = b, a
    print(a, b)

    # 单元素元组必须加逗号，否则是括号表达式（(1) 只是普通括号）
    print((1,))  # 单元素元组，逗号不能少
    print(type((1,)))  # <class 'tuple'>

    # 典型用法：作为函数返回值打包多个结果
    # def 定义函数（第 5 章细讲）；line: str 和 -> tuple[...] 是类型标注，给人/检查器看的提示，不强制
    def parse_line(line: str) -> tuple[str, int, str]:
        name, score, dept = line.split("-")
        return name, int(score), dept

    print(parse_line("张三-88-后端"))

    # 与列表互转（不可变结构适合做 dict 的键、set 的元素）
    key = (1, 2)
    print({key: "ok"})
    print(list(location), tuple([1, 2, 3]))  # noqa: C409 列表与元组互转（第 2 章已见过 noqa，这里不再重复解释）

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 print((1,)) 的 type 行是 int 还是 tuple 吗？
#    逗号在 (1,) 里到底起什么作用？
# Q2（破坏）：把 L31 的 print((1,)) 改成 print((1)) 再跑一次，
#    那行从 (1,) 变成什么？为什么少了个逗号就"变性"了？
# Q3（连接）：函数 return a, b, c 其实返回的就是元组，
#    下一章 05_sets.py 里什么结构能塞进 set 做元素？什么不行？
