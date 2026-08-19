"""控制流 · continue 语句

跳过本次迭代，进入下一次循环

学习目标
  1. 能指出 1..7 循环里 continue 跳过了哪几个数、break 在第几个数
     触发，并在纸上重现输出 "1 3 5"
  2. 能各用一句话说清 continue 与 break 的本质区别（作用范围），
     并回答：第一个例子里把 continue 换成 break，会打印几行
  3. 能解释 process() 里卫语句 `if "amount" not in row: return`
     放在函数开头的作用，并预测 process({}) 的输出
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

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：range(1, 8) 的循环里，continue 跳过了哪几个数、break 在第几个数触发？
#    纸上先写出「1 3 5」那一行的输出；再预测 process({}) 打印什么。
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L23 的条件 `if not c["applied"]:` 改成 `if c["applied"]:` ——
#       邀约发给了谁？（李四？为什么）
#    b. 把 L33 的 `if n == 7:` 改成 `if n == 9:` —— 数字行从「1 3 5」变成什么？
# Q3（连接）：continue 只能跳过「不感兴趣的」数据；如果数据不是少个字段，
#    而是类型就错了（比如把 "abc" 当数字），靠它接不住——exceptions/01_handling.py 的主角登场。
