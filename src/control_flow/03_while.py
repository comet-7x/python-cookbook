"""控制流 · while 语句

条件循环、与 for 的区别、infinite loop 与 break 组合
"""

if __name__ == "__main__":
    # 适合「次数未知，靠条件终止」的场
    retries = 3
    attempts = 0
    while retries > 0:
        attempts += 1
        print(f"第 {attempts} 次尝试调度面试官")
        # 假设第三次才成功
        if attempts == 3:
            print("调度成功")
            break  # break = 立刻退出当前循环（05_break 细讲）
        retries -= 1

    # 累加到阈值
    total = 0
    n = 1
    while total < 100:
        total += n
        n += 1
    print(
        f"1+2+...+{n - 1} = {total}（首次达到/超过 100 用了 {n - 1} 项）"
    )  # 循环里 n += 1 已多加了一次，所以打印 n-1 项

    # while True + break 是经典"无限循环直到某条件"写法
    # 做「取一个处理一个」的流：队列空了（取到 None）就 break 结束
    queue = ["A1", "B2", "C3", None, "D4"]
    while True:
        item = queue.pop(0) if queue else None  # .pop(0)：弹出并删掉第一个元素（第 3 章细讲）
        if item is None:
            break
        print(f"处理 {item}")

    # 危险：忘记更新条件的无限循环
    # i = 0
    # while i < 3:
    #     print(i)
    #     # 漏了 i += 1，这里会一直打印 0
    # 运行前先想清楚：终止条件一定会被某条路径改变吗？
