"""类 · 类变量与实例变量

谁该用类变量、谁该用实例变量，以及混淆二者的经典坑

学习目标
  1. 能预测 p1.shared.append 之后 p2.shared 打印什么，并解释为什么
     "只动了 p1，p2 也变了"
  2. 能解释 DepartmentCorrect 为什么安全：headcount 与 default_size
     各存在哪、改 d1 为什么带不动 d2
  3. 能用一句话说出"可变共享"坑的本质（两个对象指向同一个 list）
  4. 能说出文件末尾三条经验法则分别适用于什么场景
"""


class DepartmentCorrect:
    """正确写法：想"每实例独立"就在 __init__ 里给实例挂同名属性。"""

    default_size = 10  # 类变量当"默认值模板"用

    def __init__(self, name: str):
        self.name = name
        self.headcount = self.default_size  # 实例属性，各实例独立


def main() -> None:
    print("=== 经典坑：可变对象被多个实例共享 ===")

    # 类上的 list，所有"没有自己同名实例属性"的实例都指向同一个 list
    class Pool:
        shared = []  # 危险：一个 list，所有实例共用

    p1 = Pool()
    p2 = Pool()
    p1.shared.append("张三")
    print(f"p1 加人后: p1={p1.shared}, p2={p2.shared}")  # p2 也被带上了张三

    print("\n=== 正确写法 ===")
    print(DepartmentCorrect("前端"))
    d1 = DepartmentCorrect("后端")
    d2 = DepartmentCorrect("算法")
    d1.headcount += 1  # 只影响 d1
    print(f"d1.headcount={d1.headcount}, d2.headcount={d2.headcount}")
    print("类上的 default_size 不变:", DepartmentCorrect.default_size)

    # 经验法则：
    # - 描述"每个对象独有的" → 实例属性（self.x）
    # - 描述"这类所有对象共通的、只读的" → 类属性（类名.x）
    # - 需要被改的共享状态 → 谨慎，优先用实例或外部存储，避免可变共享


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前，p1 加人后 p2 的 shared 是什么？（提示：p1 和 p2 的
#    shared 是同一个 list，还是两个不同的 list？）对照输出核对。
# Q2（破坏）：把 L30 的 `shared = []` 改成 `shared = None`，再跑看 p1 加人那一行
#    抛什么错？（提示：None 没有 append；这就是"可变默认值"要小心的原因）
# Q3（连接）：下一节 06_inheritance.py 的 Employee/Engineer 就是靠"子类
#    加自己的实例属性、复用父类逻辑"来避免这种共享坑的。
