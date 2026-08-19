"""数据类型 · 列表

索引、切片、方法、列表推导式（含不可变元素的坑）

学习目标
  1. 能说出 append / insert / remove / del 四个操作分别按什么定位（值还是下标）
  2. 能解释为什么 backup.append(0) 之后 scores 里没有多 0，而 alias.append(2) 有
  3. 能解释 grid 里 copy 这种"每行拷贝"的写法在防什么
  4. 能写出等价于 [n for n in numbers if n % 2 == 0] 的 for+append 版本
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测"别名对照"打印的 backup / scores 各是几分？
#    （为什么 backup 停在 6 而 scores 是 7——append 到谁头上去了？）
# Q2（破坏）：把 L47 的 [row[:] for row in grid] 改成 grid[:] 再跑一次，
#    "原 grid 第一行"从 [1, 2] 变成什么？谁把 99 写进了原列表？
# Q3（连接）：这里的 [n for n in numbers if ...] 是推导式家族的第一位，
#    06_dictionaries.py 里的大括号版本长什么样，它还会变出什么来？
