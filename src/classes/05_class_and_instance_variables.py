"""类 · 类变量与实例变量

谁该用类变量、谁该用实例变量，以及混淆二者的经典坑
"""


class Department:
    """部门：dept_name 是实例属性，headcount 是类变量陷阱演示。"""

    def __init__(self, name: str):
        self.name = name
        # 错误示范：本意想"每个部门独立的 headcount"，却直接改类上的同名变量
        self.headcount = 0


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
