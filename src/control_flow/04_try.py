"""控制流 · try 语句

基础异常捕获：try / except / else

学习目标
  1. 能解释 else 块的执行规则，并说出本文件两段 try/except/else 里
     哪段执行了 else、哪段没有，原因各是什么
  2. 能预测 parse(None) 走哪个分支、返回什么，并解释为什么抛的是
     TypeError 而不是 ValueError（float(None) 错在"类型"不在"字符串"）
  3. 能一句话说出 except Exception 兜底的风险：会把哪类 bug "藏起来"
  4. 能说清 `1 / 0` 在什么时刻抛错、为什么它后面的 print(result)
     一行都执行不到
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
    # 故意传 None 触发 TypeError 分支；检查器会提前警告"类型不符"，这里就是要看它运行时炸
    print(parse(None))  # pyright: ignore[reportArgumentType]

    # 用 Exception 兜底（谨慎：会吞掉 KeyboardInterrupt 之外的所有错）；
    # 生产代码应捕获具体异常，否则会把本应暴露的 bug 藏起来
    try:
        result = 1 / 0
        print(result)  # 执行不到
    except Exception as e:
        print(
            f"兜底捕获: {type(e).__name__}: {e}"
        )  # .__name__ 取异常的类型名（字符串），如 ZeroDivisionError

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：两段「对照」try 里 else 各执行了没有？运行前你能说清原因吗？
#    parse(None) 会返回什么？为什么它走 TypeError 分支而不是 ValueError 分支？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L18 的 `int("12")` 改成 `int("1x2")` —— 第一行输出从「转换成功」变成什么？
#    b. 把 L35 的 `int("80")` 改成 `int("abc")` —— 「最终价格」还在吗？
#       「折扣输入非法」一共打了几遍？
# Q3（连接）：这里只讲了 try/except/else；finally、异常类型树和
#    traceback 怎么读，是下一章 exceptions/01_handling.py 的主角。
