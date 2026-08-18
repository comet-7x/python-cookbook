"""控制流 · if 语句

条件分支、elif 链、嵌套与三元表达式
"""

if __name__ == "__main__":
    candidates = [
        {"name": "张三", "gpa": 3.9, "years": 2},
        {"name": "李四", "gpa": 3.2, "years": 5},
        {"name": "王五", "gpa": 3.5, "years": 0},
    ]

    # 基础 if / elif / else
    for c in candidates:
        if c["years"] == 0:
            level = "校招"
        elif c["years"] < 3:
            level = "初级"
        else:
            level = "资深"
        print(f"{c['name']}: {level}")

    # 条件为 true/false 的取值规则（truthy/falsy）
    gpa = 3.8
    print("可进面试" if gpa >= 3.5 else "需加试")  # 三元表达式：简洁的单层 if

    # 组合条件
    can_skip = gpa > 3.8 and c["years"] >= 2
    print(f"李四可跳过笔试: {gpa > 3.5 and c['years'] >= 2}")

    # 嵌套 if：能用提前返回（guard clause）拍平时就别嵌套
    def screen(name, gpa, years):
        if gpa < 3.0:
            return "GPA 不达标，直接淘汰"
        if years == 0:
            return "校招流程"
        return "社招流程"

    print(screen("张三", 3.9, 2))
    print(screen("王五", 2.9, 2))
