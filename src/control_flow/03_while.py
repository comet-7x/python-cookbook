"""控制流 · while 语句

条件循环、与 for 的区别、infinite loop 与 break 组合

学习目标
  1. 能解释第一个 while 里 `retries > 0` 和 `retries -= 1` 如何配合
     保证「最多尝试 3 次」，以及为什么第 3 次成功后不再减
  2. 能手推 1+...+13=91、再 +14=105，所以打印「用了 14 项」；
     预测把阈值 100 改成 50 后的输出
  3. 能解释 queue 例子里 None 扮演什么角色，while True + break
     为什么是「循环到特定事件为止」的写法
  4. 能指出文件末尾注释掉的无限循环例子缺了哪一行，并说出为什么
     运行前要确认「终止条件一定会被某条路径改变」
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前手算——「首次达到/超过 100 用了 ____ 项」是 13 还是 14？
#    queue 那段为什么只处理 A1 B2 C3，D4 去哪了？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L24 的 `attempts == 3` 改成 `attempts == 4` —— 「调度成功」还会打印吗？
#       第一段输出和原来差在哪？
#    b. 把 L41 的 queue 改成 ["A1", "B2", None, "C3", "D4"] —— 处理到哪一项就停了？
#       停的原因是什么（谁的 None）？
# Q3（连接）：本文件第一段用 break 提前结束 while，while True + break 是它的变体；
#    control_flow/05_break.py 会讲清 break 到底「跳出哪一层」。
