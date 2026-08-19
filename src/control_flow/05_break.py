"""控制流 · break 语句

立即退出当前（最内层）循环

学习目标
  1. 能手推 1²=1、2²=4、3²=9，说清答案为什么是 3；并预测
     如果去掉 break，输出会多出什么
  2. 能解释「外层仍在继续」为什么打了 3 次：break 跳出了哪一层、
     没有跳出哪一层
  3. 能说清 first_divisible 里 `return n` 和 break 的行为差别
     （break 后还需要什么额外代码），以及找不到时返回什么
  4. 能说清 for...else 的 else 何时执行，最后一例为什么没执行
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前手推——「第一个平方尾数为 9 的正整数」是 3 还是 7？
#    「外层仍在继续」会打印几次？（break 只跳出内层，外层有 3 轮）
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L20 的 break 改成 pass —— 「第一个...尾数为 9」从 1 行变成几行？
#       最后打印的是哪个 n？
#    b. 把 L45 的 `t > 10` 改成 `t > 100` —— 「没有大于 10 的」出现了，
#       for...else 的 else 到底在什么条件下执行？
# Q3（连接）：L37 用 return 直接结束整个函数，比 break 更直接；
#    break「退出」和 continue「跳过」的对比，是下个文件 control_flow/06_continue.py 的主角。
