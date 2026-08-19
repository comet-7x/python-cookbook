"""补充 · 生成器

yield 让函数变成"惰性"的：一次只产出一个值，需要时才计算。
惰性 = 不预先计算，要值的时候现算，没要就不算。
对比 list：生成器是"挤牙膏"，list 是"一次性全倒出来"。

学习目标
  1. 能回答：count_interviews(3) 这个括号"一调"，函数体执行了吗？
     （提示：含 yield 的函数调用只返回生成器对象，函数体要 next/for 驱动才算）
  2. 能说出"惰性"对内存的好处，并解释为什么 fibonacci() 能"无限"产出却
     不撑爆内存
  3. 能预测连续调 next(gen2) 三次分别取到几个值、第四次会抛什么异常
     （提示：值为 1、2、3，再取就 StopIteration）
  4. 能回答：islice(fibonacci(), 10) 为什么能安全地取"前 10 个"而不会
     把无限序列全算出来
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：count_interviews(3) 那个"生成轮次"的日志，是在 next() 之前
#    还是之后才打印？（提示：yield 之前那句 print 只在每次驱动时才执行）
# Q2（破坏）：把 L49 的 `count_interviews(3)` 改成 `count_interviews(2)`
#    再跑，"next:" 之后会多出什么异常？为什么第三次取就没了。
# Q3（连接）：生产者-消费者里"生产者逐个 yield / 消费者逐个取"正是
#    生成器思想，跨进程版见 multithreading/.../05_queue_ipc.py，它用
#    Queue 让"产"和"消"不同步。
