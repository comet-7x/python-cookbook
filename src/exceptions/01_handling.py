"""异常 · 处理异常

try / except / else / finally 的完整形态与异常类型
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
    divide("a", 2)  # TypeError 被捕获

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
