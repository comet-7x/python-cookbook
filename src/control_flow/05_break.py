"""控制流 · break 语句

立即退出当前（最内层）循环
"""

if __name__ == "__main__":
    # 找到第一个满足条件的就停，避免无谓遍历
    for n in range(1, 100):
        if n * n % 10 == 9:
            print(f"第一个平方尾数为 9 的正整数: {n}（{n}^2={n * n}）")
            break

    # break 只跳出一层，不会同时跳出所有嵌套层
    outer = 0
    for i in range(3):
        for j in range(3):
            if j == 1:
                break  # 只退出内层 j
        outer = i
        print(f"外层仍在继续: i={i}")

    # break 与 return 的区别：break 退循环，函数仍在继续；
    # 若只想"找到就结束整个函数"，用 return 更干净
    # （def/参数/return 第 5 章细讲，这里先看 return 提前退出循环的效果）
    def first_divisible(numbers, divisor):
        for n in numbers:
            if n % divisor == 0:
                return n  # 直接返回，比 break 后再接判断更直接
        return None

    print(first_divisible([1, 3, 5, 8], 2))

    # 配合 for...else：找到就 break（else 不执行）；没找到才执行 else
    targets = [7, 11, 13]
    for t in targets:
        if t > 10:
            break
    else:
        print("没有大于 10 的")
    print("break 之后这行照常执行（它在主流程里，在 for/else 之外）")
