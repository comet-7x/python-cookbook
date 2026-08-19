"""标准库速览 · 日期时间

datetime 四大类：date / time / datetime / timedelta
"""

from datetime import date, datetime, timedelta

if __name__ == "__main__":
    now = datetime.now()
    print(f"当前 datetime: {now!r}")
    print(f"date 部分: {now.date()}, time 部分: {now.time()}")

    # 格式化输出（strftime）
    # 格式码速查：%Y 四位年 / %m 两位月 / %d 日 / %H 24小时时 / %M 分 / %S 秒
    print("格式化:", now.strftime("%Y-%m-%d %H:%M:%S"))
    # locale = 系统区域设置；要输出中文星期需系统 locale 支持，这里不强求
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
    # 闰年才有 2 月 29 日；2024-02-29 是合法日期，所以这个链式比较才是 True（也可用 calendar.isleap）
    print(f"是否闰年: {date(2024, 1, 1) < date(2024, 2, 29) < date(2024, 3, 1)}")

    # unix 时间戳 = 从 1970-01-01 00:00:00 UTC 起算的秒数，各系统交换时间的通用表示
    print(f"unix 时间戳: {now.timestamp():.0f}")
    print(f"反向还原: {datetime.fromtimestamp(now.timestamp())!r}")

    # 注意：以上都是不带时区的「naive」时间；真实项目涉及时区请用 datetime.timezone
