"""控制流 · if 语句

条件分支、elif 链、嵌套与三元表达式
"""

if __name__ == "__main__":
    candidates = [
        {"name": "张三", "gpa": 3.9, "years": 2},
        {"name": "李四", "gpa": 3.2, "years": 5},
        {"name": "王五", "gpa": 3.5, "years": 0},
    ]

    # 基础 if / elif / else（for 循环正式讲在 02_for，这里先借用）
    for c in candidates:
        if c["years"] == 0:
            level = "校招"
        elif c["years"] < 3:
            level = "初级"
        else:
            level = "资深"
        print(f"{c['name']}: {level}")

    # 条件表达式（三元）；条件本身的真值规则（truthy/falsy）第 2 章 05_logical 讲过
    gpa = 3.8
    print("可进面试" if gpa >= 3.5 else "需加试")  # 三元表达式：简洁的单层 if

    # 组合条件：and 要求两个条件同时为真
    li_si = {"name": "李四", "gpa": 3.2, "years": 5}  # 固定取李四这一条，避免用上一轮循环残留的变量
    can_skip = li_si["gpa"] > 3.8 and li_si["years"] >= 2
    print(f"{li_si['name']}可跳过笔试: {can_skip}")  # 3.2 > 3.8 为 False，and 整体即 False

    # 嵌套 if：能用提前返回（guard clause，卫语句）拍平时就别嵌套
    # 卫语句：在函数开头先拦下不满足的情况并 return，让主干只处理正常情况
    # （def 定义函数、return 返回值，第 5 章细讲，这里先看效果）
    def screen(name, gpa, years):
        if gpa < 3.0:
            return "GPA 不达标，直接淘汰"
        if years == 0:
            return "校招流程"
        return "社招流程"

    print(screen("张三", 3.9, 2))
    print(screen("王五", 2.9, 2))
