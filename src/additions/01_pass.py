"""补充 · pass 语句

pass 是"空操作占位符"：语法上需要一个块、但暂时不想写任何东西时，
用 pass 占位，让语法完整
"""


def process_candidate(candidate: str):
    # 先搭好函数骨架，具体逻辑还没想好 / 还没实现
    if not candidate:
        pass  # 空分支：先占位，否则 if 下面没语句会 SyntaxError


def main() -> None:
    # 1. 占位一个还没实现的函数体
    def todo():
        pass  # 先能运行、能 import，逻辑后面补

    print("todo():", todo())

    # 2. 搭类骨架（先定义结构，方法体待填）
    class Scheduler:
        def schedule(self):
            pass

        def cancel(self):
            pass

    print("类骨架:", Scheduler().schedule())

    # 3. 占位一个空循环 / 空异常分支
    for i in range(3):  # noqa: B007 故意什么都不做，只占位
        pass

    try:  # noqa: SIM105 故意用空分支演示 try/except 的占位写法
        pass
    except Exception:
        pass

    # 与 continue/break 的区别：pass 什么都不做继续往下（按正常流程），
    # continue 是"跳过本轮剩余代码进入下一轮"
    for i in range(3):
        print(f"pass 后继续 -> {i}")

    # 对照：continue 循环里 i == 1 那一轮被跳过，输出里没有 1
    for i in range(3):
        if i == 1:
            continue
        print(f"continue 后 -> {i}")

    print("pass 只保证语法完整，不会控制流程")


if __name__ == "__main__":
    main()
