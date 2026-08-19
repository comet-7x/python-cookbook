"""数据类型 · 列表

索引、切片、方法、列表推导式（含不可变元素的坑）
"""

if __name__ == "__main__":
    scores = [88, 92, 76, 95, 81]

    print(scores[0], scores[-1])
    print(scores[1:3])  # [92, 76]
    print(scores[::-1])

    # 可变：原地修改
    scores[0] = 90
    scores.append(85)  # 末尾追加
    scores.insert(0, 99)  # 指定位置插入
    scores.remove(99)  # 按值删除第一个匹配
    del scores[0]  # 按位置删除

    print(scores, len(scores), max(scores), min(scores), sum(scores))

    # 切片是浅拷贝：改副本不影响原列表；直接引用（别名）会同步变化
    backup = scores[:]
    backup.append(0)
    scores.append(1)
    print("切片拷贝不受影响:", len(backup) < len(scores))
    alias = scores  # 直接引用（别名），不是拷贝
    alias.append(2)  # 原列表跟着变
    print("别名对照:", len(backup), len(scores))  # 6 7

    # 列表推导式：一行构造列表的惯用写法，比 for+append 简洁，Python 社区叫 Pythonic
    numbers = list(range(1, 21))  # range 生成一串整数，list() 收进列表
    evens = [n for n in numbers if n % 2 == 0]
    # 字典推导式：花括号写 键: 值，一次造字典（06_dictionaries 细讲）
    squares = {n: n * n for n in range(1, 6)}
    print(evens)
    print(squares)

    # 坑：嵌套列表的浅拷贝
    grid = [[1, 2], [3, 4]]
    copy = [row[:] for row in grid]  # 每行都要单独拷贝，否则仍共享
    # "共享"指两个列表引用同一批行对象；不单独拷贝时改 copy[0] 会连 grid[0] 一起改
    copy[0][0] = 99
    print("原 grid 第一行:", grid[0])  # [1, 2] 未受影响
