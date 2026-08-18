"""类 · 多重继承

MRO（方法解析顺序）与钻石继承的冲突解决
"""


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
    """同时继承 A 和 B，都不再重写 greet，走 MRO 找第一个实现。"""


class Diamond(A, B):
    """钻石场景：A、B 都继承 Base 都重写，C 谁也不重写时的解析顺序。"""


def main() -> None:
    c = C()
    print(c.greet())  # 从 A 开始，A 的 super() 按 MRO 跳到 B，B 再跳 Base
    print("C 的 MRO:", [k.__name__ for k in C.__mro__])

    d = Diamond()
    print("\nDiamond.greet:", d.greet())
    print("Diamond 的 MRO:", [k.__name__ for k in Diamond.__mro__])

    # 关键规则（C3 线性化）：
    # - 父类永远排在子类后面
    # - 保持声明顺序 (A, B) 的相对次序
    # - 每个类只出现一次
    # 冲突时（如 A 和 B 都想把 Base 放最后且顺序矛盾）会抛 TypeError

    # 实践建议：多重继承多用"混入"（Mixin，只加能力不造状态），
    # 有状态的多继承容易让心智负担暴涨，优先组合而非继承


if __name__ == "__main__":
    main()
