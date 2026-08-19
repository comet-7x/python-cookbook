"""控制流 · if 语句

条件分支、elif 链、嵌套与三元表达式

学习目标
  1. 能指出 张三/李四/王五 各自的 level 由 if/elif/else 的哪一行判出；
     预测把王五的 years 从 0 改成 1 后他会变成什么级别
  2. 能说清 can_skip 为什么是 False（and 在组合条件里的作用），
     并预测改成 or 后的输出
  3. 能解释 screen() 里卫语句（guard clause）的作用：为什么把两种
     不满足的情况先 return，主干就比嵌套 if 干净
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 张三/李四/王五 各落到 初级/资深/校招 的哪一格吗？
#    「李四可跳过笔试:」打印 True 还是 False？和你想的一致吗？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L25 的 `< 3` 改成 `< 2` —— 哪个候选人的级别变了？为什么是他？
#    b. 把 L37 的 `and` 改成 `or` —— 最后一行 False 变成什么？
# Q3（连接）：文件开头「借用」的 for 循环是下个文件 control_flow/02_for.py
#    的主角；它还提供 range/enumerate/zip，遍历 candidates 还能怎么换花样？
