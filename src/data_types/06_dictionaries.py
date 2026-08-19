"""数据类型 · 字典

键值存储、取值、遍历、推导式

学习目标
  1. 应能回答：d["age"] 与 d.get("age") 在键不存在时分别发生什么？
  2. 能解释 {**base, **extra} 里 name 为什么是"李四（更新）"，换顺序会怎样
  3. 能解释 defaultdict(list) 凭什么可以 counter[room] 直接 append
  4. 能说清 dict(zip(cols, vals, strict=True)) 里 zip 和 strict 各干了什么
"""

# 从标准库 collections 导入 defaultdict（键不存在时自动给默认值的字典）
from collections import defaultdict

if __name__ == "__main__":
    resume = {"name": "张三", "skills": ["Python", "SQL"], "gpa": 3.8}

    print(resume["name"])  # 键不存在直接 KeyError
    print(resume.get("age"))  # None
    print(resume.get("age", "未提供"))  # 缺省值

    # 3.8+ 合并与更新
    base = {"name": "李四"}
    extra = {"gpa": 4.0, "name": "李四（更新）"}
    # 字典字面量里 ** 表示"把这个字典的键值对全部摊进来"，extra 的 name 会覆盖 base 的
    print({**base, **extra})  # extra 优先

    # 遍历：键、值、键值对
    for k, v in resume.items():
        print(f"  {k} = {v}")

    # 键查找是 O(1)；键必须可哈希（list/dict 不能当键，tuple/set 可以）
    # 嵌套结构：defaultdict 省掉判空
    # 普通 dict 要 counter[room] 前判断 key 不存在就先建；defaultdict(list) 自动用 [] 兜底
    counter = defaultdict(list)
    for person, room in [("张三", 3), ("李四", 5), ("王五", 3)]:
        counter[room].append(person)
    print(dict(counter))

    # 字典推导式与字典合并
    squares = {n: n * n for n in range(1, 6)}
    print(squares)
    d = {"a": 1}
    d.update({"b": 2, "c": 3})
    print(sorted(d))  # 直接 sorted(d) 是对"键"排序；想按值排要用 key 参数（进阶）

    # 从 CSV 行批量构建字典的小技巧
    header = "name,age,dept"
    row = "张三,25,研发"
    cols = header.split(",")  # ['name', 'age', 'dept']
    vals = row.split(",")  # ['张三', '25', '研发']
    # strict=True：两边长度不等直接报错（3.10+）
    print(dict(zip(cols, vals, strict=True)))  # zip 按位配对成键值对，dict 收拢

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 resume.get("age") 与 resume.get("age", "未提供")
#    分别打印什么吗？两行差在哪一个参数上？
# Q2（破坏）：把 L26 的 print({**base, **extra}) 改成 print({**extra, **base})
#    再跑一次，name 从"李四（更新）"变回什么？谁后摊谁优先？
# Q3（连接）：dict(zip(cols, vals)) 把两串拼成了表，
#    下一章 07_type_casting.py 里 list(dict) 又只留下了什么？
