"""函数 · 关键字参数

按名传参：可读性 + 位置无关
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
