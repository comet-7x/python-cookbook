"""函数 · 函数定义

def 与 return：函数是最小的可复用执行单元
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
