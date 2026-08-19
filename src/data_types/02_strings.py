"""数据类型 · 字符串

切片、格式化、常用方法、不可变性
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
