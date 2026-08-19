"""函数 · 函数定义

def 与 return：函数是最小的可复用执行单元

学习目标
  1. 能解释 `def calc_offer(...)` 那一行执行时，函数体是否运行了；
     预测 calc_offer(20000, 5000) 的输出
  2. 能解释「无返回值函数 -> None」里 None 从哪来：不写 return
     时函数返回什么
  3. 能说清 parse_line 的 `return int(score), name, dept` 到底
     返回了什么对象，调用处的 `score, name, dept =` 对它做了什么
"""


def calc_offer(base_salary: int, level_bonus: int = 0) -> int:
    """按 base + bonus 计算 offer 金额。"""
    total = base_salary + level_bonus
    return total


def main() -> None:
    # def 只是定义，此时不执行函数体
    offer = calc_offer(25000)
    print(f"普通 offer: {offer}")
    offer_p7 = calc_offer(30000, 8000)
    print(f"高级 offer: {offer_p7}")

    # return 之后函数体即停止执行
    # 不写 return 的函数会返回 None
    def mark_done(name: str):
        print(f"  {name} 已标记完成")

    print("无返回值函数 ->", mark_done("张三"))

    # 多个返回值本质是返回一个元组
    def parse_line(line: str):
        name, score, dept = line.split("-")
        return int(score), name, dept

    score, name, dept = parse_line("张三-88-后端")
    print(f"name={name} score={score} dept={dept}")


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能算出「高级 offer」是 30000+8000 等于多少吗？
#    「无返回值函数 ->」后面为什么跟的是 None 而不是空白？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L18 的 `return total` 注释掉 —— 前两个 offer 打印成什么？
#       为什么"没写 return"不等于"没返回"（返回了 None）？
#    b. 把 L40 的解包 `score, name, dept =` 改成直接 `print(parse_line(...))`
#       —— 输出多出一行 (88, '张三', '后端')：这说明了什么？（后面的 print 会报 NameError）
# Q3（连接）：L25 的 def mark_done 定义在 main 内部又用到它——
#    "函数里再定义函数、内层引用外层变量"正是 functions/02_scopes.py 的主角。
