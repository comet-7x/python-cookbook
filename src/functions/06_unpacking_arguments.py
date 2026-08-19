"""函数 · 解包参数

调用时用 * 解包序列、** 解包字典
"""


def arrange(name: str, room: str, date: str) -> str:
    return f"{name} -> {room} @ {date}"


def main() -> None:
    # * 解包：把序列摊平成多个位置参数
    args = ["张三", "3号会议室", "周一"]
    print(arrange(*args))  # 等价 arrange("张三", "3号会议室", "周一")

    # 序列里混了"位置 + 关键字"时用 ** 解包字典补关键字
    kw = {"date": "周二"}
    print(arrange("张三", "视频", **kw))

    # 经典应用：转发配置（装饰器、工厂常用）
    # 这是个「工厂」：传进去的 room/level 被 **fixed 记下来，返回的 invite 每次调用都能用它们
    # （和 02 的 make_counter 同一招，即闭包）
    def make_inviter(**fixed):
        def invite(name, when):
            merged = {**fixed, "date": when}
            print(f"  邀请 {name}: {merged}")

        return invite

    invite = make_inviter(room="3号会议室", level="P6")
    invite("王五", "周三晚")  # invite("王五", "周三晚") → name=王五, when=周三晚 → 存进 date 键

    # ** 解包字典更新（后者覆盖前者）
    defaults = {"room": "默认", "date": "无"}
    overrides = {"room": "视频"}
    final = {**defaults, **overrides}
    print(final)  # room 被覆盖


if __name__ == "__main__":
    main()
