"""数据类型 · 集合

无序、自动去重、交并差运算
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
