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
    # def 定义一个小函数（第 5 章细讲）：被调用时会打印一行，我们靠“有没有打印”判断它执行没有
    def boom():
        print("  （不应该执行到这里）")
        return True

    # 下一行末尾的 noqa 标记是告诉代码检查器 ruff「这行是故意这么写，别报」，与运行无关
    print(False and boom())  # noqa: SIM223 故意演示短路：boom 不会被调用
    print(True or boom())  # noqa: SIM222 故意演示短路：boom 不会被调用

    # 真值判断（truthy / falsy）：
    # 0, 0.0, "", [], {}, (), None, False 为假，其余均为真
    # [] 空列表、{} 空字典、"" 空字符串（容器第 3 章细讲），先记住它们代表“空”
    falsy = [0, 0.0, "", [], {}, None, False]
    # [v for v in falsy if not v] 是一行版 for 循环：把 falsy 里“假”的都挑出来（for 第 4 章细讲）
    print([v for v in falsy if not v])  # 全部被筛出
