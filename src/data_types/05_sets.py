"""数据类型 · 集合

无序、自动去重、交并差运算

学习目标
  1. 能解释 set 去重却不保序时，list(dict.fromkeys(raw)) 这个借道技巧在做什么
  2. 应能回答：backend ^ frontend 与 backend - frontend 差在哪一侧？
  3. 能解释为什么 list 和 dict 不能当集合元素（提示：可哈希）
  4. 能说出 add / discard / remove / update 各自何时报什么错
"""

if __name__ == "__main__":
    applied = {"张三", "李四", "王五"}  # 重复元素自动消失
    # 花括号里放一堆没有冒号的值 = 集合；和字典 {"k": v} 的花括号长得像但含义不同
    print(applied)
    print(len(applied))  # 3

    # set 去重但不保序；想保序就借道 dict（键天然去重且按插入顺序），再从键变回列表
    raw = ["a", "b", "a", "c", "b"]
    print(list(dict.fromkeys(raw)))  # ['a', 'b', 'c']

    # 集合运算
    backend = {"张三", "王五"}
    frontend = {"李四", "赵六", "张三"}
    print(backend & frontend)  # 交集 {张三}
    print(backend | frontend)  # 并集
    print(backend - frontend)  # 差集 {王五}
    print(backend ^ frontend)  # 对称差（在两边出现、但不同时属于两个集合的）
    print("backend ⊆ 全员:", backend <= applied)

    # 成员判断 O(1)，远快于 list 的 O(n)（第 2 章 07 讲过：O(1) 快 O(n) 慢）
    print("张三" in applied)

    # 集合推导式：花括号=集合、方括号=列表，写法只差外壳
    print({x % 5 for x in range(10)})  # {0, 1, 2, 3, 4}

    # 可增删元素：add / discard
    # 集合元素必须"可哈希"——内容稳定、能算出唯一标识；
    # list/dict 内容会变、算不出稳定标识，所以不能当集合元素（也不能当字典键）
    applied.discard("赵六")  # 不存在也不报错（remove 会 KeyError）
    applied.update(["孙七", "张三"])  # 批量添加，重复自动忽略
    print(applied)

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 backend ^ frontend 打印哪几个人吗？
#    （张三在两边，他该不该出现在对称差里？为什么？）
# Q2（破坏）：把 L41 的 applied.update(["孙七", "张三"]) 里的 "张三" 改成 "孙八"
#    再跑一次，最后一行从 4 个人变成几个人？"重复自动忽略"体现在哪？
# Q3（连接）：这里的 {x % 5 for x in ...} 是推导式家族的第三位，
#    下一章 06_dictionaries.py 里 键: 值 的花括号版长什么样？
