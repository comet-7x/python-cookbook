"""控制流 · for 语句

遍历序列、range()、enumerate()、zip()

学习目标
  1. 能不运行写出 range(2, 11, 2) 会打印的 5 个数，并说出
     range 三个数 start/stop/step 各自的角色
  2. 能解释「既要看值又要看序号」时为什么选 enumerate 而不是
     range(len(...))；预测 start 从 1 改成 0 输出的差别
  3. 能说清 for...else 的 else 块在什么条件下执行、什么条件下
     不执行；本演示里「列表里没有偶数」为什么被打印
  4. 能解释 zip 在两个序列长度不齐时立刻停止，谁被「截断」
"""

if __name__ == "__main__":
    skills = ["Python", "SQL", "Docker"]

    # 遍历列表：直接拿元素
    for s in skills:
        print(f"技能: {s}")

    # range：start/stop/step
    for n in range(2, 11, 2):
        print(n, end=" ")  # print 默认结尾加换行，end=' ' 改成空格（print 的可选参数）
    print()
    print(list(range(5, 0, -1)))  # 倒序 5..1

    # 要索引就用 enumerate，而不是 range(len(...))
    for i, s in enumerate(skills, start=1):
        print(f"  第 {i} 项: {s}")

    # zip：并行遍历多个序列，长度不齐时 3.10+ 可用 strict=True 强制等长
    names = ["张三", "李四"]
    scores = [88, 92]
    for name, score in zip(names, scores, strict=True):
        print(f"{name} 得分 {score}")

    # for...else：else 块只在循环"自然走完（未被 break）"时执行
    # （break 在 05_break 细讲，这里先理解成「没被打断」）
    for n in [1, 3, 5]:
        if n % 2 == 0:
            break
    else:
        print("列表里没有偶数")  # 这行会执行，因为没触发 break

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能写出 range(2, 11, 2) 会打印的 5 个数吗？
#    预告一下：「列表里没有偶数」这行会被打印吗？（列表里明明没有偶数可 break）
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L40 的 `[1, 3, 5]` 改成 `[2, 3, 5]` —— 最后一行输出还有吗？为什么没了？
#    b. 把 L44 的 `print("列表里没有偶数")` 注释掉 —— 输出少了几行？for 本身打印了吗？
# Q3（连接）：「列表里没有偶数」依赖 break 没触发，而 break 正是下个文件
#    control_flow/05_break.py 的主角：它退出循环时，for...else 会怎样？
