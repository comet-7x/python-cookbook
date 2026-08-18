"""标准库速览 · 日期时间

datetime 四大类：date / time / datetime / timedelta
"""

from datetime import date, datetime, timedelta

if __name__ == "__main__":
    now = datetime.now()
    print(f"当前 datetime: {now!r}")
    print(f"date 部分: {now.date()}, time 部分: {now.time()}")

    # 格式化输出（strftime）
    print("格式化:", now.strftime("%Y-%m-%d %H:%M:%S"))
    print("中文星期:", now.strftime("%A"))  # 平台 locale 依赖，可能输出英文

    # 字符串解析（strptime）：把"文本->时间"
    interview_text = "2026-03-15 14:30"
    parsed = datetime.strptime(interview_text, "%Y-%m-%d %H:%M")
    print(f"解析: {parsed!r}, 是今天吗: {parsed.date() == date.today()}")

    # 日期算术用 timedelta
    deadline = datetime(2026, 12, 31)
    days_left = (deadline - now).days
    print(f"距年底还有: {days_left} 天")
    print(f"3 天后: {(now + timedelta(days=3)).date()}")
    print(f"一周前: {(now - timedelta(weeks=1)).date()}")

    # 常见比较与判断：直接用日期，别自己算天数
    today = date.today()
    print(f"今天是 {today}，月末附近: {today.replace(day=1)}")
    print(f"是否闰年: {date(2024, 1, 1) < date(2024, 2, 29) < date(2024, 3, 1)}")

    # 性能/精度：datetime.timestamp() 转 unix 时间戳
    print(f"unix 时间戳: {now.timestamp():.0f}")
    print(f"反向还原: {datetime.fromtimestamp(now.timestamp())!r}")
