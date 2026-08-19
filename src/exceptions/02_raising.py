"""异常 · 抛出异常

raise 的用法、自定义异常类、异常链（from）

学习目标
  1. 能说出"抛内置异常"和"抛自定义异常"分别怎么写，自定义异常类该继承谁
  2. 能解释为什么让 `consume_quota` 抛异常而不是 `return -1` 之类的错误码
  3. 能回答：InsufficientQuotaError 为什么能被 except BusinessError 接住
     （提示：它继承自 BusinessError，异常类型之间有祖先关系）
  4. 能说出异常链 `from cause` 的作用，以及 __cause__ 属性里存的是什么
"""


# Exception 是全部异常的基类（第 4 章 except Exception 能兜底一切正因如此）；
# 继承它 = 造一个能被 except 接住的新错误类型
class BusinessError(Exception):
    """业务异常基类：让调用方能区分"业务规则不满足"和"系统故障"。"""


class InsufficientQuotaError(BusinessError):
    """配额不足的业务异常。"""

    def __init__(self, needed: int, remaining: int):
        # 传给基类的字符串就是异常消息，except 里打印 e 看到的正是它
        super().__init__(f"配额不足: 需要 {needed}, 剩 {remaining}")
        self.needed = needed
        self.remaining = remaining


def consume_quota(needed: int, remaining: int) -> int:
    if needed > remaining:
        raise InsufficientQuotaError(needed, remaining)
    return remaining - needed


def main() -> None:
    # raise 一个内置异常
    try:
        raise ValueError("简历解析失败：缺少必填字段")
    except ValueError as e:
        print(f"内置异常: {e}")

    # 业务异常共用一个基类：调用方能精准捕获某一种，也能 except BusinessError 一类全接
    try:
        print(consume_quota(5, 3))  # 这行不会执行
    except InsufficientQuotaError as e:
        print(f"业务异常（精准捕获）: {e}, 差额 {e.needed - e.remaining}")
    except BusinessError:
        print("业务异常（粗粒度兜底）")
    except Exception:
        print("系统级异常 —— 这里应该走告警/日志，而不是静默处理")

    # 异常链：一个异常由另一个异常引发时用 from，保留完整因果
    print("\n异常链演示：")
    try:
        try:
            int("abc")
        except ValueError as cause:
            raise BusinessError("配置解析失败") from cause
    except BusinessError as e:
        print(f"业务侧看到: {e}")
        # from X 之后，新异常多了一个 __cause__ 属性指向原异常 X，这里读的就是它
        print(f"根因（__cause__）: {type(e.__cause__).__name__}: {e.__cause__}")


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：consume_quota(5, 3) 会进哪个 except 分支、打印哪一行？
#    它没进 `except BusinessError（粗粒度兜底）` 分支，为什么？
# Q2（破坏）：把 L59 的 `from cause` 删掉再跑，"根因（__cause__）"那行
#    会变成什么？（提示：没写 from 时 __cause__ 是 None）
# Q3（连接）：这里主动 raise、调用方接住；当"抛异常的线程"和"接异常的
#    主程序"不在同一个进程时，异常该怎么传？见
#    processing/10_actor_robust.py，它是把崩溃原因打包成消息送回。
