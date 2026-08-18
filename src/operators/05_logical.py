"""运算符 · 逻辑运算

and or not
"""

if __name__ == "__main__":
    passed = True
    age_ok = False

    print(passed and age_ok)  # False
    print(passed or age_ok)  # True
    print(not passed)  # False

    # 短路求值：and 左边为假就不算右边；or 左边为真就不算右边
    def boom():
        print("  （不应该执行到这里）")
        return True

    print(False and boom())  # noqa: SIM223 故意演示短路：boom 不会被调用
    print(True or boom())  # noqa: SIM222 故意演示短路：boom 不会被调用

    # 真值判断（truthy / falsy）：
    # 0, 0.0, "", [], {}, (), None, False 为假，其余均为真
    falsy = [0, 0.0, "", [], {}, None, False]
    print([v for v in falsy if not v])  # 全部被筛出
