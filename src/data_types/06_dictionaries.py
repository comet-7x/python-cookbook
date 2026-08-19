"""数据类型 · 字典

键值存储、取值、遍历、推导式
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
