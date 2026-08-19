"""类 · 多重继承（进阶：可跳读）

MRO（方法解析顺序）与钻石继承的冲突解决

学习目标
  1. 能解释 `c.greet()` 为什么从 A 开始查（而不是 B 或 Base）
  2. 能背出 C 的 MRO 顺序（C → A → B → Base → object），并说出 A 里的
     super() 为什么跳到 B 而不是 Base
  3. 能解释为什么 Conflict(SubB, MixA) 会在类定义时就抛 TypeError，
     而不是运行时
  4. 能用 C3 线性化三条规则推出任意给定父类列表的 MRO
"""

# 本文件的 super() 不是"我直接写的父类"，而是"按 MRO 顺序的下一个类"：
# A 里的 super() 是 B，B 里的 super() 才是 Base
# MRO = Python 找方法时查类的顺序表，用 类.__mro__ 查看


class Base:
    def greet(self) -> str:
        return "Base"


class A(Base):
    def greet(self) -> str:
        print("A.greet 调用父级 super()")
        return "A -> " + super().greet()


class B(Base):
    def greet(self) -> str:
        print("B.greet 调用父级 super()")
        return "B -> " + super().greet()


class C(A, B):
    """同时继承 A 和 B，都不再重写 greet，走 MRO 找第一个实现。

    C 没写 greet，按 MRO [C, A, B, Base] 找到第一个定义了 greet 的 = A。"""


def main() -> None:
    c = C()
    print(c.greet())  # 从 A 开始，A 的 super() 按 MRO 跳到 B，B 再跳 Base
    # C.__mro__ 返回一个类组成的元组（查找顺序）；列表推导把每个类名挑出来
    print("C 的 MRO:", [k.__name__ for k in C.__mro__])

    # 关键规则（C3 线性化）：
    # - 父类永远排在子类后面
    # - 保持声明顺序 (A, B) 的相对次序
    # - 每个类只出现一次
    # 以 C(A, B) 推一遍 [C, A, B, Base]：
    # C 排最前（调用者子类），保持声明顺序 A 在 B 前，
    # Base 永远在它的子类 A/B 后面，每个类只出现一次 → [C, A, B, Base]
    #
    # 冲突时（两条规则给不出唯一顺序）会抛 TypeError：
    class SubA(Base):
        pass

    class SubB(Base):
        pass

    class MixA(SubA, SubB):
        pass

    # 下面的类会让 MRO 产生矛盾（SubB 要在 MixA 前，但 MixA 的 MRO 要求 MixA 在 SubB 前）
    try:
        # 类型检查器能静态看出这个 MRO 矛盾并报错——它说得对，这正是本例要演示的，
        # 所以标注 ignore 告诉它"我故意的"，把红去掉但代码原样保留
        class Conflict(SubB, MixA):  # pyright: ignore[reportGeneralTypeIssues]
            pass
    except TypeError as e:
        print("MRO 冲突确实会报 TypeError:", e)

    # 实践建议：多重继承多用"混入"（Mixin，只加能力不造状态），
    # 有状态的多继承容易让心智负担暴涨，优先组合而非继承


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前，C 的 MRO 顺序是什么？c.greet() 打印的最终结果
#    是哪个字母在前？对照输出核对 A 与 B 谁先被调用。
# Q2（破坏）：把 L36 的 `class C(A, B):` 改成 `class C(B, A):` 再跑，
#    c.greet() 的最终结果和 MRO 列表各变成什么？谁先被调用变了没有？
# Q3（连接）：MRO 冲突抛出的 TypeError 是一种"类创建时就失败"的异常，
#    第 8 章 exceptions/02_raising.py 讲自定义异常类时，会看到异常本身
#    也靠继承和 super().__init__ 组织成树。
