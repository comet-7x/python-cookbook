"""数据类型 · 类型转换

int / float / str / bool / list / tuple / set / dict 之间互转

学习目标
  1. 能说出 int() / float() / str() / bool() 分别把什么变成什么，以及失败时什么行为
  2. 能解释 str(12.5) 与 repr("hello") 的差别（给人看还是给程序看）
  3. 能不看运行结果就写出 bool(0)、bool("")、bool([])、bool([1]) 各是真还是假
  4. 能解释 list("abc") 与 ["abc"] 为什么一个是 3 个元素、一个是 1 个元素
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 list(line)[:3] 打印哪 3 个元素吗？
#    它和 [line] 的输出差在哪——一个 3 元素、一个 1 元素？
# Q2（破坏）：把 L33 的 print(set([1, 1, 2, 3])) 改成 print(list([1, 1, 2, 3]))
#    再跑一次，那行从 {1, 2, 3} 变成什么？去重是谁的"超能力"？
# Q3（连接）：类型只是"外壳"，真正控制走向的是值——
#    下一章 control_flow/02_for.py 的 for 就靠迭代这些容器跑起来。
