"""用户输入 · 终端输入

input() 读取、输入永远返回字符串、安全解析
"""

import getpass
import sys

# 演示时用"预设回答"替代真实键盘输入，保证脚本可直接运行。
# 真实交互时删除这个表、把下面 fake_input 换成 input() 即可。
# 每项 = (提示词, 用户答案)
PRESET = [
    ("姓名: ", "张三"),
    ("评级(0-100): ", "92"),
    ("是否录用(y/n): ", "y"),
]
# iter() 把列表变成迭代器，next() 按顺序取下一项（机制同第 10 章生成器）
_seq = iter(PRESET)


def fake_input(prompt: str) -> str:
    """模拟 input()：打印提示，返回预设答案（不带换行符）。"""
    question, answer = next(_seq)
    # end="" 省略结尾默认换行，让答案接在提示后（和真实 input() 一样）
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

    # 回显 = 敲入的字符实时显示在屏幕上；getpass 关掉回显，专门输密码用
    if sys.stdin.isatty():
        # 交互终端：这一行会真正等键盘，输几个字符按回车即可
        try:
            pwd = getpass.getpass("请输入密码: ")
            print(f"  密码长度: {len(pwd)}（内容不回显）")
        except Exception as e:
            # 这里故意宽捕获：getpass 在不同环境会抛 EOFError 等不同异常，统一兜住
            print(f"  getpass 在当前环境不可用: {e}")
    else:
        # 非交互环境（管道/CI）没有键盘，跳过密码演示，保证无人值守也能跑通
        print("  （当前环境没有键盘，跳过密码演示）")

    # 输入结束（EOF）时 input() 抛 EOFError：
    # 标准写法：try 包 input()，用户按 Ctrl-D（Mac/Linux）或 Ctrl-Z+回车（Windows）结束输入时捕获
    # 下面是真实代码，这里注释掉是因为真执行会等键盘；真正交互时取消注释运行
    # try:
    #     line = input("（若真实运行会在这里等输入）: ")
    # except EOFError:
    #     line = None
    print("\n提示: 用户不输入直接按 Ctrl-D/Ctrl-Z 时，input() 抛 EOFError")


if __name__ == "__main__":
    main()
