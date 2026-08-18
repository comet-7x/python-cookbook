"""标准库速览 · re 正则表达式

字符串模式匹配：match/search/findall/sub 四个核心函数
"""

import re

LINE = "候选人-张三-88分 | 候选人-李四-92分 | 备注: 无"

if __name__ == "__main__":
    # search：找到第一个匹配（可能不在开头）
    m = re.search(r"候选人-(\S+)-(\d+)分", LINE)
    if m:
        print(f"search 到: {m.group()!r}, 第1组 {m.group(1)!r}, 第2组 {m.group(2)!r}")

    # match：必须从开头匹配
    print("match 开头 '候选人':", bool(re.match(r"候选人", LINE)))
    print("match 开头 '88'   :", bool(re.match(r"88", LINE)))  # 中间的数字匹配不到

    # findall：返回所有匹配（有捕获组时只返回组内容）
    scores = re.findall(r"候选人-.*?-(\d+)分", LINE)
    print("所有分数:", scores)  # ['88', '92']

    # sub：替换
    masked = re.sub(r"(\d{2})\d分", r"\1X分", LINE)
    print("脱敏后:", masked)

    # 常用元字符速查
    name = "王五-5-杭州"
    print("数字 1~3 位:", re.findall(r"\d{1,3}", name))  # ['5']
    print("字母:", re.findall(r"[A-Za-z]+", "abc123def"))  # ['abc', 'def']
    print("邮箱粗略校验:", bool(re.fullmatch(r"[\w.+-]+@[\w-]+\.\w+", "hr@company.com")))

    # compile 预编译：同一正则反复用时，编译一次省重复解析
    phone_re = re.compile(r"1[3-9]\d{9}")
    print(
        "手机号校验:",
        bool(phone_re.fullmatch("13812345678")),
        bool(phone_re.fullmatch("12812345678")),
    )
