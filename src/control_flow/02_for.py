"""控制流 · for 语句

遍历序列、range()、enumerate()、zip()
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
