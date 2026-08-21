# 第 6 章 类 / Classes

> 从「一堆变量 + 函数」升级为「把相关的数据和行为封装成一个对象」：
> 本章让你理解类、实例、属性的关系，掌握三种方法、继承与多重继承。
> 学完这一章，你能读懂并改写任何含 `class` 的真实业务代码。
> 每个文件都是独立的一课，**先读文档、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_definition.py](01_definition.py) | class 语句、类/实例/属性三词含义、动态挂属性、`isinstance`/`issubclass` |
| 02 | [02_class_objects.py](02_class_objects.py) | 类属性：从类改 vs 从实例改（6 6 → 8 6）、实例属性"盖住"类属性 |
| 03 | [03_instance_objects.py](03_instance_objects.py) | `__init__`、`self`、实例属性与独立状态、`__repr__` |
| 04 | [04_method_objects.py](04_method_objects.py) | 三种方法：实例方法（self）、类方法（cls）、静态方法 |
| 05 | [05_class_and_instance_variables.py](05_class_and_instance_variables.py) | 类变量 vs 实例变量的分工、可变共享经典坑 |
| 06 | [06_inheritance.py](06_inheritance.py) | 继承与方法重写、`super()` 转发、`isinstance` 向上成立 |
| 07 | [07_multiple_inheritance.py](07_multiple_inheritance.py)（进阶·可跳读） | 多重继承与 MRO、C3 线性化、钻石继承冲突时抛 `TypeError` |

## 本章学习目标（学完本章，你应该能…）

1. 不运行代码，说出 `类`、`实例`、`属性`、`方法` 各指代什么，并解释 `Candidate.source` 为什么不需要实例也能读到
2. 预测并解释"从类改类属性 → 所有实例感知；从实例改 → 只改到该实例"（6 6 → 8 6），并能用 `__dict__` 验证值到底存在谁身上
3. 解释 `c1 = Candidate("张三", 3.9)` 这一行发生了什么：谁调用了 `__init__`、`self` 被填成了谁，以及为什么两个实例的状态互不影响
4. 各用一句话说清实例方法 / 类方法 / 静态方法分别管什么事，并预测 `@classmethod` 多造对象后计数器打印几
5. 解释子类实例为什么 `isinstance(eng, Employee)` 为 True、`super()` 在多重继承里为什么跳到按 MRO 的下一个类而不是"直接父类"，并说出可变共享坑的本质

## 上一章 / 下一章

- 上一章：[第 5 章 函数 →](../functions/README.md)
- 下一章：[第 7 章 模块 →](../modules/README.md)
