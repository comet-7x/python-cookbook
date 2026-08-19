"""类 · 方法对象

三种方法：实例方法（self）、类方法（cls）、静态方法（无绑定）

学习目标
  1. 能解释 board.add(88) 调用时 self 是怎么自动变成 board 的；
     ScoreBoard.rank() 的第一个参数又没有收到谁
  2. 能预测 from_batch 又造了 2 个评分表后 `共创建评分表:` 打印几，为什么
  3. 能解释为什么 type(board.add) 是 method、type(ScoreBoard.add) 是 function
     （"已绑定"与"还没绑定"的区别）
  4. 能各用一句话说清实例方法 / 类方法 / 静态方法分别管什么事
"""


class ScoreBoard:
    """评分表演示三类方法。"""

    counter = 0  # 用类属性统计创建了几个评分表

    def __init__(self, owner: str):
        self.owner = owner
        self.scores: list[int] = []
        ScoreBoard.counter += 1

    # 实例方法：访问/操作"实例"状态
    def add(self, score: int) -> None:
        self.scores.append(score)

    @classmethod
    def from_batch(cls, records: list[tuple[str, list[int]]]):
        """类方法：另一种构造入口（"备用构造器"的惯用法）。
        cls 就是"类这个对象本身"（调用时自动传入）；用 cls(...) 而不是写死 ScoreBoard(...)，
        将来有子类也不用改（子类 06 细讲，这里了解即可）。"""
        boards = []
        # 为每条记录造一个评分表，最后用列表把它打包返回（注意返回的是列表，不是一个对象）
        for owner, scores in records:
            b = cls(owner)
            b.scores = scores
            boards.append(b)
        return boards

    @staticmethod
    def rank(desc: bool = True) -> str:
        """静态方法：与实例/类都无关的纯计算，只是"放在类里"的命名空间组织。"""
        return "从高到低" if desc else "从低到高"


def main() -> None:
    # 实例方法：通过实例调用，self 自动传入
    board = ScoreBoard("前端组")
    board.add(88)
    board.add(95)
    print(f"{board.owner}: {board.scores}")

    # 类方法：通过类或实例调用都可，cls 是类
    boards = ScoreBoard.from_batch([("后端组", [90, 85]), ("算法组", [99])])
    for b in boards:
        print(f"{b.owner}: {b.scores}")
    print("共创建评分表:", ScoreBoard.counter)

    # 静态方法
    print("排序方式:", ScoreBoard.rank())

    # 方法本身就是对象，可以单独引用：
    # board.add 已绑定了 board，是 method 对象；ScoreBoard.add 还没绑，是普通 function 对象
    # ——方法本身也是对象，能被单独取走
    print(type(board.add))  # <class 'method'>
    print(type(ScoreBoard.add))  # <class 'function'>


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前，`共创建评分表:` 会打印 1、2 还是 3？from_batch 里
#    又造了几个？对照输出核对。
# Q2（破坏）：把 L23 的 `ScoreBoard.counter += 1` 注释掉再跑，
#    `共创建评分表:` 变成几？（提示：计数器没再被加过）
# Q3（连接）：counter 是"所有实例（含 from_batch 造出的）共写"的类变量，
#    下一节 05_class_and_instance_variables.py 就专讲这种共享状态该用谁、有什么坑。
