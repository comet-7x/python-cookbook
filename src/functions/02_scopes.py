"""函数 · 变量作用域

LEGB 查找顺序、global 与 nonlocal
"""

# 模块级变量：写在 def main() 外面的名字才是「模块级」，global 够得到的就是它
candidate = "全局张三"


def main() -> None:
    def shadow():
        candidate = "局部李四"  # 不写 global：赋值即创建局部变量，遮蔽同名的外层变量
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
    print(f"函数外现在是: {candidate}")  # 和开头不同：模块级的值真的被改成了「global 改过」

    # nonlocal：只作用于"外层函数"的变量，不能跨到模块级
    # 经典用法：闭包里的计数器
    # make_counter 返回的不是数，而是内部函数 incr 本身；incr 记住了出生时的 count
    # （函数带着自己的「出生地」叫闭包），所以 count 不会随外层函数结束消失
    def make_counter():
        count = 0

        def incr():
            # count += 1 里有赋值，Python 默认当它是要建新局部变量，还没赋值就被读 → 报错；
            # nonlocal 就是告诉它「用外层那个」（没有它会报 UnboundLocalError）
            nonlocal count
            count += 1
            return count

        return incr

    count_interviews = make_counter()
    print([count_interviews() for _ in range(4)])  # [1, 2, 3, 4]


if __name__ == "__main__":
    print("== 局部遮蔽 ==")
    main()
