"""类 · 继承

子类复写/扩展父类，super() 转发
"""


class Employee:
    """员工（父类）：通用字段与行为。"""

    def __init__(self, name: str, level: str):
        self.name = name
        self.level = level

    def salary(self) -> int:
        level_map = {"P5": 20000, "P6": 30000, "P7": 45000}
        return level_map.get(self.level, 15000)

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.name!r}, {self.level})"


class Engineer(Employee):
    """工程师（子类）：继承全部字段，追加技术栈与绩效奖金逻辑。"""

    def __init__(self, name: str, level: str, stack: list[str]):
        # super() 调用父类构造器，避免重复写 self.name = name
        super().__init__(name, level)
        self.stack = stack

    def salary(self) -> int:
        # 方法重写（override）：复用父类逻辑再叠加
        return Employee.salary(self) * 1.1  # 工程师整体上浮 10%


class Manager(Employee):
    """经理（子类）：重写 salary，加团队规模系数。"""

    def __init__(self, name: str, level: str, team_size: int):
        super().__init__(name, level)
        self.team_size = team_size

    def salary(self) -> int:
        return super().salary() + self.team_size * 2000  # super().salary 即 Employee.salary


def main() -> None:
    e = Employee("普通员工", "P5")
    eng = Engineer("研发-张三", "P6", ["Python", "Go"])
    mgr = Manager("主管-李四", "P7", 5)

    for person in (e, eng, mgr):
        print(f"{person!r} 月薪 {person.salary():,}")

    # isinstance 对父类同样为真：isinstance(Engineer 实例, Employee)
    print("\n类型判定:")
    print(isinstance(eng, Engineer), isinstance(eng, Employee), isinstance(e, Engineer))


if __name__ == "__main__":
    main()
