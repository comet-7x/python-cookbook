"""函数 · 变量作用域

LEGB 查找顺序、global 与 nonlocal

学习目标
  1. 能解释 shadow() 里的 `candidate = "局部李四"` 为什么没改到
     外层变量（赋值即创建局部变量的规则），并一句话说出 LEGB 顺序
  2. 能说出 global 与 nonlocal 各自把名字指向「哪一层」；
     预测把 make_counter 的 nonlocal count 删掉会报什么错
  3. 能解释 [1, 2, 3, 4] 怎么来的：count_interviews 存的到底是个
     什么对象，它的 count 存在哪、为什么外层函数结束后还在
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能说清「函数外仍是: 全局张三」为什么没被 shadow() 改掉吗？
#    [count_interviews() x4] 会打印 [1, 2, 3, 4] 还是 [1, 1, 1, 1]？为什么？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L20 的赋值 `candidate = "局部李四"` 改成 `= "全局张三"`（同值）——
#       「函数内:」那行变了没有？为什么"遮蔽"从输出上看不出来了？
#    b. 把 L46 的 nonlocal count 注释掉 —— [1, 2, 3, 4] 还在吗？
#       报了什么错？（提示：count += 1 里的赋值触发了什么默认行为）
# Q3（连接）：make_counter 返回的 incr「带着出生地的 count」，这种闭包写法在
#    functions/06_unpacking_arguments.py 的 make_inviter 里还会再出现一次。
