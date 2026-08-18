"""用户输入 · 终端输入

input() 读取、输入永远返回字符串、安全解析
"""

import getpass

# 演示时用"预设回答"替代真实键盘输入，保证脚本可直接运行。
# 真实交互时删除这个表、把下面 fake_input 换成 input() 即可。
# 每项 = (提示词, 用户答案)
PRESET = [
    ("姓名: ", "张三"),
    ("评级(0-100): ", "92"),
    ("是否录用(y/n): ", "y"),
]
_seq = iter(PRESET)


def fake_input(prompt: str) -> str:
    """模拟 input()：打印提示，返回预设答案（不带换行符）。"""
    question, answer = next(_seq)
    print(question, end="")
    return answer


def main() -> None:
    # input() 总是返回字符串，哪怕用户输入的是数字
    name = fake_input("姓名: ").strip()

    # 转数字前先校验，失败给用户提示而不是直接崩
    raw_score = fake_input("评级(0-100): ").strip()
    try:
        score = int(raw_score)
    except ValueError:
        score = 0
        print(f"  「{raw_score}」不是数字，按 0 分处理")
    print(f"候选人: {name}, 评级: {score}")

    # 是/否类输入：统一转小写判断，兼容 Y / yes / 是
    answer = fake_input("是否录用(y/n): ").strip().lower()
    decision = "录用" if answer in ("y", "yes", "是") else "不录用"
    print(f"录用决定: {decision}")

    # 隐藏输入（密码类）：getpass 不回显
    try:
        pwd = getpass.getpass("请输入密码: ")
        print(f"  密码长度: {len(pwd)}（内容不回显）")
    except Exception as e:
        # 非交互环境（管道/CI）下 getpass 读不到终端，这里兜住
        print(f"  getpass 在当前环境不可用: {e}")

    # 输入结束（EOF）时 input() 抛 EOFError：
    # 标准处理是 try 包一层 input()，捕获 EOFError 后优雅收尾
    print("\n提示: 用户不输入直接按 Ctrl-D/Ctrl-Z 时，input() 抛 EOFError")


if __name__ == "__main__":
    main()
