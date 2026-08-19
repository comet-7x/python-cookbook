"""函数 · 解包参数

调用时用 * 解包序列、** 解包字典

学习目标
  1. 能说出 `arrange(*args)` 与 `arrange("张三", "3号会议室", "周一")`
     为什么等价，* 号把序列摊平成了什么
  2. 能解释 make_inviter 返回的 invite 为什么每次调用都带上
     room/level（闭包记住了什么）；预测再调一次 invite("赵六", "周四") 的输出
  3. 能解释 `{**defaults, **overrides}` 里重复键 room 为什么是
     后一个字典的值，并预测把两个字典顺序换一下 final 会变成什么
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能在纸上写出 {**defaults, **overrides} 的结果吗？
#    两个字典的键冲突时，「谁的值赢」？「邀请 王五」那行的 dict 里 date 是谁给的值？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L22 的 `arrange(*args)` 改成 `arrange(args)` —— 报什么错？
#       （missing 2 required positional arguments：* 号到底拆了什么）
#    b. 把 L44 改成 `final = {**overrides, **defaults}`（两个字典换顺序）——
#       final 的 room 从「视频」变成什么？
# Q3（连接）：make_inviter 用闭包记住 **fixed，返回的 invite 每次都能用——
#    "函数接收函数、返回新函数"的套路在 functions/10_decorators.py 里升级成装饰器。
