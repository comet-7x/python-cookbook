"""函数 · 装饰器

本质：接收函数、返回新函数的高阶函数。@ 只是语法糖。

学习目标
  1. 能解释 `@trace` 为什么完全等价于 `score_resume = trace(score_resume)`，
     并说出被装饰后调用 score_resume(50) 时实际执行的是哪个函数
  2. 能按 ①②③ 把 @retry(times=3) 的三层执行顺序复述一遍，
     并预测 retry 改成 times=1 时 flaky_call 会打印什么
  3. 能解释不加 @functools.wraps 时，被装饰函数的 __name__ 会变成什么、
     为什么日志里会"查不到原函数名"
"""

import functools
import time


def trace(func):
    """打印函数名与耗时，再调用原函数。"""

    # 保留原函数的 __name__/__doc__；不加的话，wrapper 顶着「wrapper」的名字，查不到原函数名
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # perf_counter：高精度时钟，调用前取一次、调用后再取一次，差值即耗时
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"  [{func.__name__}] 耗时 {time.perf_counter() - start:.4f}s")
        return result

    return wrapper


def retry(times: int):
    """带参数的装饰器：接收配置，返回真正的装饰器。

    三层拆解：
    ① @retry(times=3) 先执行 retry(times=3)，times 传给最外层，返回 decorator；
    ② decorator 再收到被装饰的函数 flaky_call，返回 wrapper；
    ③ 之后每次调用实际跑的是 wrapper，它通过闭包记住 times，里面最多重试 times 次。
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_err = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_err = e
                    print(f"  第 {attempt} 次失败: {e}")
            # times >= 1 时循环必然执行过，last_err 一定已被赋值；
            # assert 把这个前提写给类型检查器看，否则它认为 last_err 可能还是 None
            assert last_err is not None
            raise last_err  # raise 主动抛出异常（第 8 章细讲）：重试都失败后把最后一次错误抛给调用方

        return wrapper

    return decorator


def main() -> None:
    # @trace 等价于 score = trace(score)
    @trace
    def score_resume(n: int) -> int:
        """模拟耗时评分。"""
        time.sleep(0.2)  # sleep(0.2) 停 0.2 秒，模拟耗时操作
        return n * 2

    print(score_resume(50))

    # 栈式装饰器：从下往上包，调用时从上往下执行
    @retry(times=3)
    @trace
    def flaky_call(counter: dict) -> str:
        counter["n"] = counter.get("n", 0) + 1
        if counter["n"] < 2:
            raise RuntimeError("第一次故意失败")  # RuntimeError：内置的「运行时错误」，可带一句消息
        return "成功"

    print(flaky_call({"n": 0}))  # 下面输出第 1 行来自 retry 内层（第 1 次失败），
    # 第 2 行来自 trace（成功那次才打印耗时），第 3 行是返回值「成功」


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：「[score_resume] 耗时 0.2000s」出现在返回值 100 之前还是之后？
#    运行前预测：flaky_call 的 3 次执行里，哪几次打印「耗时」行（提示：trace 在
#    retry 的哪一层、异常发生时 trace 的代码还没跑到 print）。
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L67 的 `time.sleep(0.2)` 注释掉 —— 「耗时」从 0.2000s 变成多少？
#       这说明 wrapper 量的是谁的时间？
#    b. 把 L22 和 L43 的两处 `@functools.wraps(func)` 都注释掉，然后在 L70 后手动
#       加一行 `print("check:", score_resume.__name__, flaky_call.__name__)` 再跑——
#       两个名字变成什么？（都变成 wrapper——wraps 保住了什么）
# Q3（连接）：装饰器返回的是"生成器函数外面的一层壳"也没问题——
#    生成器/迭代器见 additions/02_generators.py：@trace 装饰生成器函数，
#    耗时行会在哪一次出现？
