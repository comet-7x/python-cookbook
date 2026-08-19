"""补充 · pass 语句

pass 是"空操作占位符"：语法上需要一个块、但暂时不想写任何东西时，
用 pass 占位，让语法完整

学习目标
  1. 能说出"语法上必须有个语句、但逻辑上暂不想做"的几种场景（空函数体 /
     空类方法 / 空分支），并回答：不写 pass 会报什么错
  2. 能各用一句话说清 pass、continue、break 的区别，并预测把"pass 后继续"
     循环里的 pass 换成 continue，输出会少打印哪些数
  3. 能回答：process_candidate 里 `if not candidate: pass` 这个空分支
     "到底在做什么"（提示：什么都没做，只是让 if 语法完整）
  4. 能解释为什么 pass 能占位但 # 注释不行（提示：注释不算"语句"，块里
     至少得有一条真语句）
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测"pass 后继续"和"continue 后"各打印哪几个数？
#    为什么 continue 那组的输出里没有 1？对照上面的输出核对。
# Q2（破坏）：把 L21 的 `pass` 注释掉再跑，报什么错？为什么
#    （提示：if 块里至少得有一条真语句，注释不算语句）
# Q3（连接）：continue 是"跳过本轮"，break 是"终止整个循环"——它俩的
#    完整用法与区别见 control_flow/06_continue.py，那里还会讲卫语句。
