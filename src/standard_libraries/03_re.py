"""标准库速览 · re 正则表达式

字符串模式匹配：search/match/findall/sub 四个核心函数（外加 fullmatch/compile）。
本节正则符号密度全章最高，先速查再上代码：

    .     任意单个字符
    \\d   数字
    \\S   非空白字符
    \\w   字母/数字/下划线
    ()    捕获组（把里面内容单独记下来）
    {n,m} 重复 n~m 次
    ?     0 或 1 次
    +     1 次以上
    *     0 次以上
    ^     开头
    $     结尾
    |     或
    \\    转义（让符号只代表自己）

学习目标
  1. 能说出 search / match / findall / fullmatch 四者在"从哪里开始找、
     要匹配多少"上的差别，并解释为什么 match('88') 是 False
  2. 能预测 findall 带捕获组时返回列表里是什么——整段匹配还是组里的内容
  3. 能解释 sub 替换串里 \1 指谁，并说出"88分"被打码成"8X分"的替换模式
  4. 能说出编译一次（re.compile）后能省掉什么开销
"""

import re

LINE = "候选人-张三-88分 | 候选人-李四-92分 | 备注: 无"

if __name__ == "__main__":
    # r"..." = 原始字符串：里面的 \d \S 不被 Python 先转义，原样交给正则引擎（第 3 章见过 r 字符串）
    # search：找到第一个匹配（可能不在开头）
    m = re.search(r"候选人-(\S+)-(\d+)分", LINE)
    if m:
        print(f"search 到: {m.group()!r}, 第1组 {m.group(1)!r}, 第2组 {m.group(2)!r}")

    # match：必须从开头匹配
    print("match 开头 '候选人':", bool(re.match(r"候选人", LINE)))
    print("match 开头 '88'   :", bool(re.match(r"88", LINE)))  # 中间的数字匹配不到

    # findall：返回所有匹配（有捕获组时只返回组内容）
    scores = re.findall(r"候选人-.*?-(\d+)分", LINE)
    print("所有分数(带组):", scores)  # ['88', '92'] —— 只返回捕获组里的内容
    # 对照：同一个模式去掉捕获组 ()，返回的是整段匹配
    print("整段(不带组):", re.findall(r"候选人-.*?-\d+分", LINE))

    # sub：替换（替换串里 \1 代表第 1 个捕获组）
    # 88 分 -> 8X 分：\1 代表第一个捕获组（8）
    print("脱敏前:", LINE)
    masked = re.sub(r"(\d)\d分", r"\1X分", LINE)
    print("脱敏后:", masked)  # 张三-8X分 / 李四-9X分，分数被部分打码

    # fullmatch = 整段必须完全匹配，常用于校验（邮箱/手机号）是否合法
    # 对比：match 只要求从开头配、search 在任意位置找
    name = "王五-5-杭州"
    print("数字 1~3 位:", re.findall(r"\d{1,3}", name))  # ['5']
    print("字母:", re.findall(r"[A-Za-z]+", "abc123def"))  # ['abc', 'def']
    print("邮箱粗略校验:", bool(re.fullmatch(r"[\w.+-]+@[\w-]+\.\w+", "hr@company.com")))  # True

    # compile 预编译：同一正则反复用时，编译一次省重复解析
    phone_re = re.compile(r"1[3-9]\d{9}")
    print(
        "手机号校验:",
        bool(phone_re.fullmatch("13812345678")),  # True
        bool(phone_re.fullmatch("12812345678")),  # False：第二位必须是 3-9
    )

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——"所有分数(带组)"那行打印的是 ['88', '92']
#    还是两整段"候选人-…-…分"？对照上面的输出，和"整段(不带组)"比呢？
# Q2（破坏）：把 L44 模式里的 (\d+) 的括号去掉（变成 \d+）再跑——
#    "所有分数(带组)"那行会变成什么？它和下一行还一样吗？
# Q3（连接）：01_thread_basics.py 里每个 print 带 [名字] 前缀、日志靠它区分
#    线程；批量清洗这种日志时，re.sub 加捕获组就是主力工具。
