"""函数 · 关键字参数

按名传参：可读性 + 位置无关

学习目标
  1. 能解释为什么 send_invite(name="李四", room="视频", time_slot="下午")
     合法而第 19 行注释里那个顺序是 SyntaxError（位置/关键字混排规则）
  2. 能说出 report(*, candidate, score) 里 `*` 是干什么的；
     预测 report("张三", 90) 会报什么错
  3. 能解释「赵六」那行为什么把 date 按位置写、time_slot 却必须
     写名字（default 值能否按位置传）
"""


def send_invite(name: str, room: str, date: str = "2026-01-01", time_slot: str = "上午") -> str:
    return f"{name} -> {room} @ {date} {time_slot}"


def main() -> None:
    # 位置传参：顺序必须对
    print(send_invite("张三", "3号会议室"))

    # 关键字传参：顺序随意、可读性强
    print(send_invite(name="李四", room="视频", time_slot="下午"))

    # 混合规则：位置参数必须写在关键字参数之前
    # send_invite("王五", time_slot="下午", "5号会议室")  # SyntaxError
    print(
        send_invite("王五", time_slot="下午", room="5号会议室")
    )  # room 是按名字传的，不算位置参数，放后面也没事

    # 只允许关键字：* 单独放在参数列表里是一条分界线：
    # 它右边的参数，调用时必须写成 名字=值，不能按位置传
    def report(*, candidate: str, score: int):
        return f"{candidate}: {score} 分"

    # report("张三", 90)  # 报错：这两个参数只能按名传
    print(report(candidate="张三", score=90))

    # 典型收益：布尔值等含义不直观的实参，务必显式命名
    print(send_invite("赵六", "1号会议室", "2026-02-01", time_slot="晚间"))


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能解释为什么 `send_invite(name="李四", room="视频", time_slot="下午")`
#    合法（参数顺序和定义时不一样也 OK）？「王五」那行 room 写在 time_slot 后面为什么也不报错？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L38 的 `report(candidate="张三", score=90)` 改成 `report("张三", 90)`
#       —— 报什么错？（提示：takes 0 positional arguments）
#    b. 把 L34 report 定义里的 `*, ` 删掉 —— 再跑 a 的写法会怎样？`*` 分界线拦住了什么？
# Q3（连接）：关键字参数靠"名字"传值；**kwargs 干的是相反方向的活——
#    把一堆关键字参数收成一个字典，见 functions/05_arbitrary_arguments.py。
