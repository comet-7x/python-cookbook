"""运算符 · 成员运算

in / not in，作用于字符串、列表、元组、集合、字典（查键）

学习目标
  1. 应能回答：in 作用在字符串上判断什么？作用在字典上判断的是什么？
  2. 应能回答：列表和集合的成员查找各是什么复杂度？百万元素下耗时差多少量级？
  3. 应能回答：为什么 {"name": ...} 里 "name" in resume 是 True 而 "张三" 是 False？
"""

# import 引入 Python 自带工具箱（模块，第 7 章细讲）；time.perf_counter() 当秒表
import time

if __name__ == "__main__":
    skills = ["Python", "SQL", "Docker"]

    print("Python" in skills)  # True
    print("K8s" not in skills)  # True
    print("SQL" in ("Python", "SQL"))  # True

    # 列表要逐个元素翻（O(n)：越多越慢）；集合一步定位（O(1)：不管多少都快）
    # 高频成员判断应优先用 set
    # 下划线只是千分位分隔，1_000_000 就是一百万；range() 生成一串整数，list()/set() 分别收进列表/集合
    big_list = list(range(1_000_000))
    big_set = set(big_list)

    t0 = time.perf_counter()
    list_hit = True
    # _ 是习惯写法，表示这个变量名我不关心
    for _ in range(1000):
        list_hit = 999_999 in big_list
    list_cost = time.perf_counter() - t0

    t0 = time.perf_counter()
    set_hit = True
    for _ in range(1000):
        set_hit = 999_999 in big_set
    set_cost = time.perf_counter() - t0
    print(f"列表查找 {list_cost:.4f}s (命中={list_hit}), 集合查找 {set_cost:.4f}s (命中={set_hit})")

    # 字符串子串判断
    print("试" in "面试")  # True

    # {键: 值} 是字典（第 3 章细讲）
    # 字典只查键，不查值
    resume = {"name": "张三", "gpa": 3.8}
    print("name" in resume)  # True
    print("张三" in resume)  # False（值不在判断范围）

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测列表和集合的查找耗时各是多少量级？
#    对照输出的秒数核对，差了多少倍？
# Q2（破坏）：把 L31 的 999_999 改成 500_000（一个"中间位置"的值）再跑一次，
#    列表查找耗时从 2 秒左右变成多少？这说明列表 in 的耗时跟什么有关？
# Q3（连接）：in 背后的容器，第 3 章正主登场——data_types/03_lists.py
#    里 append/remove 等操作，就是列表这个"一排数"的全部本事。
