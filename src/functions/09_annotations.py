"""函数 · 函数注解

参数与返回值的类型注解：给人看 + 给 mypy 检查用
"""


def calc_offer(
    name: str,
    base_salary: int,
    level: str = "P6",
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

    # 用 __annotations__ 查看注解
    print("\n函数注解:", calc_offer.__annotations__)

    # 进阶用法：运行时读取注解做校验/序列化
    # 例如简易参数检查
    def validate(**kwargs):
        for param, annotation in calc_offer.__annotations__.items():
            if param in kwargs and not isinstance(kwargs[param], annotation):
                print(f"  {param} 类型不符: 期望 {annotation}, 实得 {type(kwargs[param])}")

    validate(name="张三", base_salary="30000")  # base_salary 期望 int，实得 str


if __name__ == "__main__":
    main()
