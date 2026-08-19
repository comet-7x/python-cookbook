"""控制流 · try 语句

基础异常捕获：try / except / else
"""

if __name__ == "__main__":
    # 基本形态
    try:
        value = int("12")
        print(f"转换成功: {value}")
    except ValueError:
        print("int() 拿到了非数字字符串")

    # else 块：仅在「没有抛异常」时执行——把"善后"逻辑放这里更清晰
    # 对照一：故意失败，走 except（int() 解析不了非数字串，必然抛 ValueError）
    price = 199
    try:
        discount = int("abc")
    except ValueError:
        print("折扣输入非法，按原价处理")
    else:
        print(f"走到这里才会算: {price * discount:.2f}")

    # 对照二：这次转换成功，else 真正执行善后
    try:
        discount = int("80")
    except ValueError:
        print("折扣输入非法，按原价处理")
    else:
        print(f"最终价格: {price * discount:.2f}")

    # 捕获多个异常分支（def 定义函数、: str 类型标注，第 5 章细讲）
    def parse(text: str):
        try:
            return float(text)
        except ValueError:
            return "不是数字"
        except TypeError:
            return "传入的不是字符串"

    print(parse("3.14"))
    print(parse("abc"))
    print(parse(None))

    # 用 Exception 兜底（谨慎：会吞掉 KeyboardInterrupt 之外的所有错）；
    # 生产代码应捕获具体异常，否则会把本应暴露的 bug 藏起来
    try:
        result = 1 / 0
        print(result)  # 执行不到
    except Exception as e:
        print(
            f"兜底捕获: {type(e).__name__}: {e}"
        )  # .__name__ 取异常的类型名（字符串），如 ZeroDivisionError
