"""类 · 类定义

class 语句：类是"蓝图"，实例是"按蓝图造出来的对象"
"""

# 先给四个词一个白话定义（后面全章都靠它们）：
# 对象 = 一块装着「数据 + 行为」的东西，可以用名字访问
# 类 = 造对象的模板/蓝图；实例 = 用模板造出来的一个个具体对象
# 属性 = 对象上的字段：c.name 就是读/写给对象 c 的字段，值跟着对象 c 走


class Candidate:
    """候选人：把相关的数据和行为封装在一起。"""

    pass


def main() -> None:
    c = Candidate()
    # <__main__.Candidate object at 0x...>：直接跑脚本时多一个 __main__. 前缀，表示定义在当前文件里
    print(c)
    print(type(c))  # <class __main__.Candidate>

    # 实例可以随便挂属性（Python 对象是"动态"的）
    c.name = "张三"  # c.name 是读/写给对象 c 上的一个字段，跟着对象走
    c.gpa = 3.8
    print(c.name, c.gpa)

    # 类本身是对象：可以查看、可以在调用后动态"加功能"
    Candidate.source = "内部推荐"  # 加一个类属性（= 定义在类里、属于整个类、被所有实例共享的字段）
    print(Candidate.source)

    # issubclass / isinstance：类型判断
    print(isinstance(c, Candidate))
    print(issubclass(Candidate, object))


if __name__ == "__main__":
    main()
