"""函数 · 装饰器

本质：接收函数、返回新函数的高阶函数。@ 只是语法糖。
"""

import functools
import time


def trace(func):
    """打印函数名与耗时，再调用原函数。"""

    @functools.wraps(func)  # 保留原函数的 __name__/__doc__
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"  [{func.__name__}] 耗时 {time.perf_counter() - start:.4f}s")
        return result

    return wrapper


def retry(times: int):
    """带参数的装饰器：接收配置，返回真正的装饰器。"""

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
            raise last_err

        return wrapper

    return decorator


def main() -> None:
    # @trace 等价于 score = trace(score)
    @trace
    def score_resume(n: int) -> int:
        """模拟耗时评分。"""
        time.sleep(0.2)
        return n * 2

    print(score_resume(50))

    # 栈式装饰器：从下往上包，调用时从上往下执行
    @retry(times=3)
    @trace
    def flaky_call(counter: dict) -> str:
        counter["n"] = counter.get("n", 0) + 1
        if counter["n"] < 2:
            raise RuntimeError("第一次故意失败")
        return "成功"

    print(flaky_call({"n": 0}))


if __name__ == "__main__":
    main()
