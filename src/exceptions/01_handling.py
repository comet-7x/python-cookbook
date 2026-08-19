"""异常 · 处理异常

try / except / else / finally 的完整形态与异常类型

学习目标
  1. 能说出 try/except/else/finally 各段"什么时候"执行，并预测 divide(10, 0)
     会不会打印 else（提示：else 只在"没抛异常"时才跑）
  2. 能解释为什么"成功后的善后"放 else、"必须发生的清理"放 finally，
     而不是把两者都塞进 try
  3. 能回答：为什么建议捕获具体的 IndexError，而不是裸 except / except Exception
  4. 能读懂 traceback：哪几行是调用链、最后哪一行是"错误类型 + 消息"
"""

import traceback


def divide(a: float, b: float):
    """完整四段式演示：try 里只算不 return，让 else/finally 都在输出里现形。"""
    try:
        if b == 0:
            # 主动抛出（这里为了演示，生产中应让 1/0 自然抛 ZeroDivisionError）
            raise ZeroDivisionError("除数不能为 0")
        result = a / b
    except ZeroDivisionError as e:
        print(f"  捕获 ZeroDivisionError: {e}")
        return 0.0
    except (TypeError, ValueError) as e:
        # 一个分支可捕获多种异常
        print(f"  捕获类型/值错误: {e}")
        return None
    else:
        # 仅当 try 块【没有抛异常】时执行——放"成功后的善后"比放 try 后更清晰
        # （若 try 里直接 return 会提前退出、else 被跳过——所以本文件把 return 挪到函数末尾）
        print("  else: 没有异常，处理成功")
    finally:
        # 无论是否异常、是否 return/break 都会执行——放"必须发生的清理"
        print("  finally: 收尾（释放资源、关连接）")
    return result


def main() -> None:
    print("divide(10, 2)")
    divide(10, 2)

    print("divide(10, 0)")
    divide(10, 0)

    print("divide('a', 2)")
    # 故意传字符串：检查器静态就能看出不对，这里要的正是运行时那个被捕获的 TypeError
    divide("a", 2)  # pyright: ignore[reportArgumentType]  # TypeError 被捕获

    # 精确定位：尽量捕获具体异常而不是裸 except / except Exception
    # 裸捕获 = except: 后面不写任何异常名；它会把 KeyboardInterrupt
    # （用户按 Ctrl+C 中断程序时的异常）、编程 bug 一起吞掉，问题被掩盖
    try:
        items = [1, 2, 3]
        items[10]
    except IndexError as e:
        print(f"IndexError 现场: {e}")
        # 打印完整 traceback，阅读地图：
        # 第 1 行 Traceback (most recent call last): = 下面是调用链
        # 中间各 File "...", line N 行 = 出错代码一行行往回指（从里往外）
        # 最后一行 = 错误类型 + 具体消息（如 IndexError: list index out of range）
        traceback.print_exc()


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：divide(10, 2)、divide(10, 0)、divide('a', 2) 三组调用，
#    各打印了哪几行？其中只有哪一组打印了 "else: 没有异常"？else 什么
#    时候才执行？
# Q2（破坏）：把 L26 的 `return 0.0` 注释掉再跑，divide(10, 0) 之后程序
#    为什么炸出 UnboundLocalError？（提示：except 分支 return 是唯一能正常
#    走到函数末尾之外的出口）
# Q3（连接）：这里只在"接"异常；真正"造"异常用的是什么语句？它就是
#    本章 02_raising.py 的主角，自定义异常类还会带来什么新能力？
