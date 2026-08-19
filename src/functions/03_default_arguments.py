"""函数 · 默认参数

默认值、可变默认值的经典陷阱
"""

import datetime  # 引入标准库 datetime 工具箱（import 第 7 章细讲）


def schedule_room(room: str, date: str = None) -> str:
    # date=None 再在函数内转成当天，这是处理"默认=当前时间"的正确姿势
    if date is None:
        # date.today() 取今天日期，.isoformat() 转成 '2026-08-18' 这样的字符串
        date = datetime.date.today().isoformat()
    return f"{room} @ {date}"


# 反面教材：可变默认值在 def 执行时只创建一次，所有调用共享同一对象！
# 默认值在「定义函数那一刻」就算好并存起来，之后每次调用都复用同一个对象
def buggy_add_skill(skill: str, applied: list = []):  # noqa: B006 故意演示这个坑
    applied.append(skill)
    return applied


def good_add_skill(skill: str, applied: list = None):
    if applied is None:
        applied = []
    applied.append(skill)
    return applied


def main() -> None:
    print(schedule_room("3号会议室"))
    print(schedule_room("视频", "2026-01-01"))

    print("=== 可变默认值陷阱 ===")
    print(buggy_add_skill("Python"))  # ['Python']
    print(buggy_add_skill("SQL"))  # ['Python', 'SQL']  ← 上次的残留！
    print(buggy_add_skill("Docker"))  # 继续累积

    print("=== 正确写法 ===")
    print(good_add_skill("Python"))  # ['Python']
    print(good_add_skill("SQL"))  # ['SQL'] ← 每次都是全新列表


if __name__ == "__main__":
    main()
