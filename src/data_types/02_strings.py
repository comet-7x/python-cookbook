"""数据类型 · 字符串

切片、格式化、常用方法、不可变性

学习目标
  1. 能不查文档写出 s[2:9] 的结果，并说清 start/stop 的开闭规则
  2. 能解释为什么 s.replace(...) 之后 s 本身没有变
  3. 给定一个切片（如 s[::-1]），能预测它取到哪些字符
  4. 能说出 join 与 split 谁是它的逆操作，各自的方向是什么
"""

if __name__ == "__main__":
    s = "interview-2024"
    #  下标: 0123456789...（负下标从 -1 开始倒数）

    # 索引与切片：[start:stop] 取第 start 个到 stop 之前（不含 stop）；step 为负=倒着取
    print(s[0], s[-1])  # i 4
    print(s[2:9])  # terview
    print(s[::-1])  # 4202-weivretni
    print(s.upper())  # INTERVIEW-2024

    # 不可变：原地改不了，"修改"总是产生新字符串
    print(s.replace("2024", "2026"))

    # 格式化：f-string（推荐）、str.format、% 三种
    name, count = "张三", 5
    print(f"{name} 已面 {count} 人")
    print("{} 已面 {} 人".format(name, count))  # noqa: UP032 旧写法留作对照
    # noqa 是告诉检查器 ruff "这行故意用旧写法，别报"（第 2 章已见过 noqa，这里不再重复解释）
    # %s 按字符串填、%d 按整数填
    print("%s 已面 %d 人" % (name, count))  # noqa: UP031
    print(f"{3.14159:.2f}  {1234500:,}  {0.85:.0%}")

    # 常用方法速览
    raw = "  简历_2024.pdf "
    print(repr(raw.strip()))  # 去首尾空白；repr 打印"带引号的程序视角"，能看清空格是否真被去掉
    print(["a", "b", "c"])  # ['a', 'b', 'c'] 先用列表当例子，下一行 join 把它拼成字符串
    print(",".join(["a", "b", "c"]))  # a,b,c
    print("abc".startswith("a"), "abc".endswith("c"))
    print("a_b_c".replace("_", "-"))
    print("abc123".isdigit(), "abc".isalpha())

    # 转义字符与原始字符串
    print("第一行\n第二行\t制表符")
    print(r"C:\new\project")  # 原样输出反斜杠，适合写文件路径

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测 s[2:9] 取到哪几个字符吗（"erview" 还是 "terview"）？
#    stop=9 为什么切到 t-e-r-v-i-e-w 而不是含第 9 个字符？
# Q2（破坏）：把 L36 的 raw.strip() 改成 raw（即去掉 .strip()）再跑一次，
#    该行从 '简历_2024.pdf' 变成什么？repr 帮你看见了什么？
# Q3（连接）：split / join 就是"字符串 ↔ 列表"的桥，
#    下一章 03_lists.py 的主角正是列表，join 的结果还能怎么拆回去？
