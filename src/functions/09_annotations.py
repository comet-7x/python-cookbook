"""函数 · 函数注解

参数与返回值的类型注解：给人看 + 给 mypy 检查用

学习目标
  1. 能解释为什么 `add_bonus("三万")` 能一路运行到 `+` 才抛 TypeError，
     而不是在调用处就被拦下（注解在运行时的角色）
  2. 能说出 calc_offer.__annotations__ 打印出的 dict 里有哪些键，
     以及 `skills: list[str] | None` 在运行时是个"什么东西"（不是类型对象）
  3. 能解释 validate() 里 `if not isinstance(annotation, type)` 这句
     为什么必须存在，去掉它会对哪个参数出问题
"""


def calc_offer(
    name: str,
    base_salary: int,
    level: str = "P6",
    # list[str] 表示「元素是 str 的列表」，| None 表示「也可以是 None」
    skills: list[str] | None = None,
) -> dict:
    """注解本身不影响执行，只是静态声明预期类型。"""
    return {
        "name": name,
        "salary": base_salary,
        "level": level,
        "skills": skills or [],
    }


def main() -> None:
    # 运行时可以"故意"传错类型，注解不会阻止——它不是强制
    print(calc_offer("张三", 30000))
    print(calc_offer("李四", 35000, "P7", ["Python", "Go"]))

    # 真撞墙演示：传 str 当 int，注解不拦，运行到真正做运算才 TypeError
    def add_bonus(base_salary: int, bonus: int = 1000) -> int:
        return base_salary + bonus

    try:
        # 本章的核心演示：注解在运行时不强制。ignore 只是让静态检查器闭嘴，
        # 它并不改变运行结果——下一行照样会炸出 TypeError，这就是"注解不是保险"的证据
        add_bonus("三万")  # pyright: ignore[reportArgumentType]  # 传 str 当 int：注解不会阻止
    except TypeError as e:
        print(f"  运行到加法才炸: {e}")

    # 用 __annotations__ 查看注解
    print("\n函数注解:", calc_offer.__annotations__)

    # 进阶用法：运行时读取注解做校验/序列化
    # 例如简易参数检查：遍历每个带注解的参数，用 isinstance 核实实参类型
    # isinstance(x, T) 判断 x 是不是 T 类型
    def validate(**kwargs):
        for param, annotation in calc_offer.__annotations__.items():
            # list[str] | None 这类复合注解的运行时校验需要额外逻辑，这里只查基础类型
            if not isinstance(annotation, type):
                continue
            if param in kwargs and not isinstance(kwargs[param], annotation):
                print(f"  {param} 类型不符: 期望 {annotation}, 实得 {type(kwargs[param])}")

    validate(name="张三", base_salary="30000")  # base_salary 期望 int，实得 str


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：「运行到加法才炸」的完整报错是
#    can only concatenate str (not "int") to str —— 运行前你能说出"为什么炸在 + 号
#    而不是调用处"吗？（注解不拦截）
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L34 的 `calc_offer("李四", 35000, "P7", [...])` 改成
#       `calc_offer("李四", 35000, 7)` —— 输出 dict 的 level 变成什么？报错了吗？
#    b. 把 L61 的 `validate(...)` 改成 `validate()`（不传任何实参）——
#       末尾那行「base_salary 类型不符」还在吗？（validate 靠什么才能核对类型）
# Q3（连接）：__annotations__ 能存注解；__doc__ 能存文档——
#    装饰器靠的则是 __name__/__doc__ 的"保留"，见 functions/10_decorators.py 的 wraps。
