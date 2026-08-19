"""类 · 继承

子类复写/扩展父类，super() 转发

学习目标
  1. 能解释 Engineer 实例为什么既有 name/level（父类给）又有 stack（自己加），
     分别由哪个 __init__ 设置的
  2. 能算出三种人的月薪：Employee 20,000、Engineer 乘 1.1、Manager 加
     团队系数，并说出 33,000.0 为什么带小数点而 55,000 不带
  3. 能解释 isinstance(eng, Employee) 为什么为 True、isinstance(e, Engineer)
     为什么为 False
  4. 能说清 Manager 里 super().salary() 跳到了哪个函数
"""


class Employee:
    """员工（父类）：通用字段与行为。"""

    def __init__(self, name: str, level: str):
        self.name = name
        self.level = level

    def salary(self) -> float:
        # 标注 float 而不是 int：子类可能返回小数（见 Engineer 的 *1.1）。
        # 子类重写时返回类型不能比父类更宽，父类先留出余地才不会打架；
        # 另外类型系统里 float 本来就接受 int，这里 return 整数完全合法
        level_map = {"P5": 20000, "P6": 30000, "P7": 45000}
        return level_map.get(self.level, 15000)

    def __repr__(self) -> str:
        # type(self).__name__ 取类名（字符串），所以 Manager 实例会打出 Manager(...)
        return f"{type(self).__name__}({self.name!r}, {self.level})"


class Engineer(Employee):
    # 括号里写父类 = 继承：自动拥有它全部字段/方法，还能改写/追加
    """工程师（子类）：继承全部字段，追加技术栈与绩效奖金逻辑。"""

    def __init__(self, name: str, level: str, stack: list[str]):
        # super() 调用父类构造器，避免重复写 self.name = name
        super().__init__(name, level)
        self.stack = stack

    def salary(self) -> float:
        # 方法重写（override）：复用父类逻辑再叠加
        # 写法显式点名父类，等价于 super().salary()；super() 更常用
        # （不写死父类名，多重继承时不会出错，07 细讲）
        return Employee.salary(self) * 1.1  # 工程师整体上浮 10%


class Manager(Employee):
    """经理（子类）：重写 salary，加团队规模系数。"""

    def __init__(self, name: str, level: str, team_size: int):
        super().__init__(name, level)
        self.team_size = team_size

    def salary(self) -> float:
        # 标注 float 只是"不小于"的承诺；运行时这里是整数加法，真跑出来仍是 int（55,000 无小数点）
        return super().salary() + self.team_size * 2000  # super().salary 即 Employee.salary


def main() -> None:
    e = Employee("普通员工", "P5")
    eng = Engineer("研发-张三", "P6", ["Python", "Go"])
    mgr = Manager("主管-李四", "P7", 5)

    for person in (e, eng, mgr):
        # Engineer 乘 1.1 得 float（33,000.0），Manager 整数加法得 int（55,000），
        # 格式差异来自运算类型
        print(f"{person!r} 月薪 {person.salary():,}")

    # isinstance 对父类同样为真：isinstance(Engineer 实例, Employee)
    print("\n类型判定:")
    print(isinstance(eng, Engineer), isinstance(eng, Employee), isinstance(e, Engineer))


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前，三个人的月薪各是多少？Engineer 的 33,000.0 为什么
#    带小数点而 Manager 的 55,000 不带？对照输出核对。
# Q2（破坏）：把 L60 的 `super().salary() + self.team_size * 2000` 改成
#    `self.team_size * 1000` 再跑，Manager 月薪变成多少？（提示：父类 45,000
#    没有了，只剩团队系数 5*1000=5,000）
# Q3（连接）：下一节 07_multiple_inheritance.py 里 Manager 这种"只继承一个父类"
#    的 super() 会遇上多个父类争抢顺序的问题，MRO 会怎么排？
