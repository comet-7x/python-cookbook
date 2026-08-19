"""补充 · 生成器

yield 让函数变成"惰性"的：一次只产出一个值，需要时才计算。
惰性 = 不预先计算，要值的时候现算，没要就不算。
对比 list：生成器是"挤牙膏"，list 是"一次性全倒出来"。
"""

# islice：从迭代器里只取前 N 个
from itertools import islice


def count_interviews(total: int):
    """生成器函数：含 yield，调用它不执行函数体，返回生成器对象。"""
    for round_no in range(1, total + 1):
        print(f"  （真正执行到这里才发生：产出第 {round_no} 轮）")
        yield round_no  # 暂停，把值交给调用方


def fibonacci():
    """无限生成器：斐波那契数列。因为惰性，可以"无限"而内存只占常量。"""
    a, b = 0, 1
    while True:
        yield a
        # 同时赋值：右边 (b, a+b) 先按当前值整体算完，再一起赋给 a, b
        a, b = b, a + b


def main() -> None:
    # list 推导：立即构造出全部数据，占内存
    big_list = [n * n for n in range(1_000_000)]
    print(f"list 长度 {len(big_list)}，已占内存")

    # 生成器表达式：同样写法加括号，惰性求值，不立即算
    gen = (n * n for n in range(1_000_000))
    print(f"生成器对象: {type(gen)}（还没有算任何值）")

    # 手动驱动
    # next(对象) 取下一个值：生成器从上次 yield 暂停处继续跑，直到下一个 yield
    gen2 = count_interviews(3)
    print("next:", next(gen2))  # 1
    print("next:", next(gen2))  # 2
    print("next:", next(gen2))  # 3
    # StopIteration 是生成器"没有下一个值"时抛出的内部异常，for 会替你接住
    try:
        next(gen2)  # 第 4 次
    except StopIteration:
        print("值取完了：for 循环就是在这里自动停下的")

    # for 是 next() 的封装，遇 StopIteration 自动停
    collected = [v for v in count_interviews(3)]  # noqa: C416 故意用推导式展示 for 驱动
    print("for 驱动收集:", collected)

    # 无限生成器 + islice：取前 N 个就停，不会把内存撑爆（OOM, out of memory）
    first_10 = list(islice(fibonacci(), 10))
    print("前 10 个斐波那契数:", first_10)

    # 惰性链式处理：数据管道里生成器省掉中间的大 list
    # 这里只是示意，真实大文件/大数据流才体现优势
    total = sum(x for x in range(1000) if x % 2 == 0)
    print(f"1~999 偶数和: {total}（sum 直接吃生成器，不建中间 list）")


if __name__ == "__main__":
    main()
