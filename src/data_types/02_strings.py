"""数据类型 · 字符串

切片、格式化、常用方法、不可变性
"""

if __name__ == "__main__":
    s = "interview-2024"

    # 索引与切片：s[start:stop:step]，stop 不含
    print(s[0], s[-1])  # i 4
    print(s[2:9])  # erview
    print(s[::-1])  # 4202-weiwtneri
    print(s.upper())  # INTERVIEW-2024

    # 不可变：原地改不了，"修改"总是产生新字符串
    print(s.replace("2024", "2026"))

    # 格式化：f-string（推荐）、str.format、% 三种
    name, count = "张三", 5
    print(f"{name} 已面 {count} 人")
    print(f"{name} 已面 {count} 人")
    print("%s 已面 %d 人" % (name, count))  # noqa: UP031 三种风格对照，% 留作旧代码示例
    print(f"{3.14159:.2f}  {1234500:,}  {0.85:.0%}")

    # 常用方法速览
    raw = "  简历_2024.pdf "
    print(repr(raw.strip()))  # 去首尾空白
    print(["a", "b", "c"])  # ['a', 'b', 'c']
    print(",".join(["a", "b", "c"]))  # a,b,c
    print("abc".startswith("a"), "abc".endswith("c"))
    print("a_b_c".replace("_", "-"))
    print("abc123".isdigit(), "abc".isalpha())

    # 转义字符与原始字符串
    print("第一行\n第二行\t制表符")
    print(r"C:\new\project")  # 原样输出反斜杠，适合写路径/正则
