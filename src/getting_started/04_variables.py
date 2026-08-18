"""入门 · 变量

命名规则、赋值方式、变量与类型的关系
"""


def main() -> None:
    # 变量无需声明类型，赋值即创建
    candidate_name = "张三"
    interview_count = 5
    gpa = 3.8
    print(f"{candidate_name}: 已面 {interview_count} 轮, GPA {gpa}")

    # 动态类型：同一个变量可以先后指向不同类型的对象
    # 变量本质是"名字 → 对象"的引用，不是容器
    value = 42
    print(f"value = {value}, type = {type(value)}")
    value = "changed to str"
    print(f"value = {value}, type = {type(value)}")

    # 命名规则：
    # - 只能以字母或下划线开头，可含数字（age OK, 2age / my-var 报错）
    # - 区分大小写（Age 和 AGE 是不同变量）
    # - 保留字（if / for / class ...）不能用作变量名
    # 惯例 PEP 8：变量用小写下划线 style（snake_case）
    candidate_id = 1024
    MAX_RETRY = 3  # 常量惯例全大写下划线
    print(f"第 {candidate_id} 号候选人, 排期最多重试 {MAX_RETRY} 次")

    # 多变量赋值
    a, b, c = 1, 2, 3
    print(f"a={a} b={b} c={c}")

    # 交换两个变量（无需临时变量，右侧先整体求值）
    a, b = b, a
    print(f"交换后 a={a} b={b}")

    # 一个名字绑定多个对象，再同时改名
    x = y = 10
    x = 20  # 只影响 x，y 仍指向 10
    print(f"x={x} y={y}")


if __name__ == "__main__":
    main()
