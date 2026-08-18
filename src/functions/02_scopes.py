"""函数 · 变量作用域

LEGB 查找顺序、global 与 nonlocal
"""


def main() -> None:
    # 赋值即创建局部变量，遮蔽同名的外层变量
    candidate = "全局张三"

    def shadow():
        candidate = "局部李四"  # 不写 global，这是新的局部变量
        print(f"函数内: {candidate}")

    print(f"函数外: {candidate}")
    shadow()
    print(f"函数外仍: {candidate}")  # 外层值没被影响

    # global：声明"我要用的是模块级那个"
    def use_global():
        global candidate
        candidate = "global 改过"
        print(f"函数内(改后): {candidate}")

    use_global()
    print(f"函数外现在是: {candidate}")

    # nonlocal：只作用于"外层函数"的变量，不能跨到模块级
    # 经典用法：闭包里的计数器
    def make_counter():
        count = 0

        def incr():
            nonlocal count  # 没有它 count += 1 会报 UnboundLocalError
            count += 1
            return count

        return incr

    count_interviews = make_counter()
    print([count_interviews() for _ in range(4)])  # [1, 2, 3, 4]


if __name__ == "__main__":
    print("== 局部遮蔽 ==")
    main()
