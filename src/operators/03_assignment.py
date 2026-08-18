"""运算符 · 赋值运算

= += -= *= /= //= %= **=
"""

if __name__ == "__main__":
    score = 100

    score += 10
    score -= 5
    score *= 2
    print(f"score = {score}")  # 210

    # 链式赋值：从左到右依次绑定
    a = b = c = 0
    print(f"a={a} b={b} c={c}")

    # Python 3.8+ 海象运算符 :=：表达式内赋值
    # 最经典用法：while 循环里「取一个 + 判断非空」，省掉中间变量
    data = [10, 20, 30, 0]  # 0 作为结束哨兵
    while (item := data.pop(0)) != 0:
        print(f"处理 {item}")
    # 输出: 处理 10 / 处理 20 / 处理 30
