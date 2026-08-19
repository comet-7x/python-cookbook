"""运算符 · 成员运算

in / not in，作用于字符串、列表、元组、集合、字典（查键）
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
