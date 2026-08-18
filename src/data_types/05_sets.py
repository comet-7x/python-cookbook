"""数据类型 · 集合

无序、自动去重、交并差运算
"""

if __name__ == "__main__":
    applied = {"张三", "李四", "王五"}  # 重复元素自动消失
    print(applied)
    print(len(applied))  # 3

    # 去重保序要用 dict.fromkeys（set 不保序）
    raw = ["a", "b", "a", "c", "b"]
    print(list(dict.fromkeys(raw)))  # ['a', 'b', 'c']

    # 集合运算
    backend = {"张三", "王五"}
    frontend = {"李四", "赵六", "张三"}
    print(backend & frontend)  # 交集 {张三}
    print(backend | frontend)  # 并集
    print(backend - frontend)  # 差集 {王五}
    print(backend ^ frontend)  # 对称差（两边只出现一次的）
    print("backend ⊆ 全员:", backend <= applied)

    # 成员判断 O(1)，远快于 list 的 O(n)
    print("张三" in applied)

    # 集合推导式
    print({x % 5 for x in range(10)})  # {0, 1, 2, 3, 4}

    # 可变异原：add / discard（元素必须可哈希，list/dict 本身不能进 set）
    applied.discard("赵六")  # 不存在也不报错（remove 会 KeyError）
    applied.update(["孙七", "张三"])  # 批量添加，重复自动忽略
    print(applied)
