"""控制流 · continue 语句

跳过本次迭代，进入下一次循环
"""

if __name__ == "__main__":
    # 跳过不感兴趣的元素
    candidates = [
        {"name": "张三", "applied": True},
        {"name": "李四", "applied": False},
        {"name": "王五", "applied": True},
    ]

    for c in candidates:
        if not c["applied"]:
            continue  # 没投递的不处理，直接下一位
        print(f"向 {c['name']} 发送面试邀约")

    # continue 与 break 对比
    # break：终止整个循环
    # continue：只跳过"这一次"
    for n in range(1, 8):
        if n % 2 == 0:
            continue  # 偶数跳过
        if n == 7:
            break  # 遇到 7 终止
        print(n, end=" ")  # 1 3 5（end= 见 02_for）
    print()

    # 经典"卫语句"拍平多层 if，让主干更干净
    def process(row: dict):
        if "amount" not in row:
            print("字段缺失，跳过")
            return
        # 后续逻辑只处理字段齐全的行

    process({"amount": 100})
    process({})
