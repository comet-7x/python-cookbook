"""类 · 类定义

class 语句：类是"蓝图"，实例是"按蓝图造出来的对象"
"""


class Candidate:
    """候选人：把相关的数据和行为封装在一起。"""

    pass


def main() -> None:
    c = Candidate()
    print(c)  # <Candidate object at 0x...>
    print(type(c))  # <class __main__.Candidate>

    # 实例可以随便挂属性（Python 对象是"动态"的）
    c.name = "张三"
    c.gpa = 3.8
    print(c.name, c.gpa)

    # 类本身是对象：可以查看、可以在调用后动态"加功能"
    Candidate.source = "内部推荐"  # 加一个类属性
    print(Candidate.source)

    # issubclass / isinstance：类型判断
    print(isinstance(c, Candidate))
    print(issubclass(Candidate, object))


if __name__ == "__main__":
    main()
