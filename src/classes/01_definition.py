"""类 · 类定义

class 语句：类是"蓝图"，实例是"按蓝图造出来的对象"

学习目标
  1. 能分别说出 `print(c)` 与 `print(type(c))` 各打印了什么，并解释
     `__main__.` 前缀代表什么
  2. 能解释为什么 `Candidate.source = "内部推荐"` 之后，不经过任何实例也能
     读到 Candidate.source
  3. 能解释 isinstance(c, Candidate) 为真的前提条件（c 是怎么来的）
  4. 能说出类、实例、属性三个词各自指代对象里的什么
"""

# 本文件整篇在演示"对象是动态的、属性可以后挂"，而类型检查器（Pylance/pyright）
# 只认类里声明过的属性，会把 c.name = ... 报成"属性未知"。这里的红不是 bug，
# 是检查器和演示意图冲突，所以整文件关掉这一条规则（其他规则照常生效）。
# 正式项目里请在 __init__ 里显式定义属性，而不是靠动态挂——那才是检查器想要的写法。
# pyright: reportAttributeAccessIssue=false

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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测 print(type(c)) 会打印什么？它和 print(c) 的第一行
#    有什么共同点？对照输出核对 __main__.Candidate 前缀的含义。
# Q2（破坏）：把 L44 的 `Candidate.source = "内部推荐"` 注释掉再跑，
#    L45 的 print 会抛什么错？（提示：类上根本没有这个名字了）
# Q3（连接）：本文件只是"空壳类"，下一节 02_class_objects.py 会给这个
#    蓝图的"类本身"挂容量、楼号这类共享属性，看它怎么被所有实例共用。
