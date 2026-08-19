"""类 · 实例对象

__init__ 初始化器、self、实例属性
"""


class Candidate:
    """候选人实例：每个对象都有自己的 name/gpa/rounds。"""

    def __init__(self, name: str, gpa: float):
        # __init__ 在创建实例时自动调用；方法第一个形参固定叫 self（代表"当前这个实例"），
        # 调用 c1.advance() 时 Python 自动把 c1 填进 self，所以调用不用写 self
        self.name = name  # self.name 挂到这个实例上；右边 name 是传进来的参数，同名只为省事
        self.gpa = gpa
        self.rounds = 0  # 每位候选人初始都是 0 轮

    def advance(self) -> str:
        """推进到下一轮面试。"""
        self.rounds += 1
        return f"{self.name} 进入第 {self.rounds} 轮"

    def __repr__(self) -> str:
        # 控制 print(c) / repr(c) / 交互回显的输出
        # {x!r} 用 repr 显示：字符串会带引号
        return f"Candidate(name={self.name!r}, gpa={self.gpa}, rounds={self.rounds})"


def main() -> None:
    c1 = Candidate("张三", 3.9)
    c2 = Candidate("李四", 3.4)

    # 每个实例的独立状态
    c1.advance()
    c1.advance()
    print(c1)  # __repr__ 生效
    print(c2)  # 李四 rounds 不受张三影响

    # 实例属性存在实例自己的 __dict__ 里（= c1 自己的属性字典，见 02）
    print("c1 属性表:", c1.__dict__)

    # 同一个类不同实例，方法共享但状态独立
    print(c1.advance())
    print(c2.advance())


if __name__ == "__main__":
    main()
