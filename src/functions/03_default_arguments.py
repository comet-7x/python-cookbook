"""函数 · 默认参数

默认值、可变默认值的经典陷阱

学习目标
  1. 能解释 schedule_room 为什么默认 date=None 再在函数内转换，
     而不直接写 `date=date.today()`（默认值何时被计算）
  2. 能解释 buggy_add_skill 三次调用的输出为什么是
     ['Python'] / ['Python', 'SQL'] / ['Python', 'SQL', 'Docker']：
     默认列表创建了几次、被谁共享
  3. 能说清 good_add_skill 的写法如何修复这个坑，并指出两种写法
     输出差异从哪一行开始
"""

import datetime  # 引入标准库 datetime 工具箱（import 第 7 章细讲）


def schedule_room(room: str, date: str | None = None) -> str:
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


def good_add_skill(skill: str, applied: list | None = None):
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 buggy_add_skill 第二次调用打印 ['Python', 'SQL']
#    而不是 ['SQL'] 吗？那个列表对象是「def 那一行」创建的还是「每次调用」创建的？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L29（buggy 里的）`applied.append(skill)` 注释掉 —— buggy 三次都打印 []，
#       列表还共享吗？（区别在打印还是共享？）
#    b. 把 L33 good_add_skill 的默认 `applied: list | None = None` 改回 `= []` ——
#       「正确写法」两行输出从 ['Python']/['SQL'] 变成什么？
# Q3（连接）：默认值只在 def 执行时算一次——那"把参数原样打包成元组/字典"
#    的 *args/**kwargs 是怎么收集实参的？见 functions/05_arbitrary_arguments.py。
