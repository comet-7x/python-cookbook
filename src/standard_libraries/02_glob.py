"""标准库速览 · glob 文件通配

用 shell 风格的通配符（* ? [abc]）批量匹配文件

学习目标
  1. 能分别说出 * ? 各匹配什么，并预测 notes_0?.* 和 notes_*.txt 各命中几个文件
  2. 能解释 ** 为什么必须配 recursive=True 才生效，去掉后输出少一段还是空
  3. 能说出 glob.glob 和 Path.glob 返回的是 str 还是 Path，顺序保证吗
  4. 能解释最后一段为什么打印"字符数"而不是"字节数"，和 ls -l 的数字差在哪
"""

import glob
from pathlib import Path

# 示例文件位于本章节目录的 glob_files/
HERE = Path(__file__).parent
GLOB_DIR = HERE / "glob_files"

if __name__ == "__main__":
    # 基本用法：返回匹配路径的列表
    pattern = str(GLOB_DIR / "notes_*.txt")
    found = glob.glob(pattern)
    print(f"匹配 {pattern!r}:")
    for p in found:
        print("  ", p)

    # ? 匹配单个字符
    # glob.glob 返回顺序由操作系统决定，不保证有序；要稳定就 sorted()（下一段就是这么做的）
    print("\n单个字符通配 notes_0?.* ：")
    for p in glob.glob(str(GLOB_DIR / "notes_0?.*")):
        print("  ", p)

    # ** 递归：匹配任意层级的子目录，但必须加 recursive=True 才生效
    print("\n递归 **/*.md ：")
    for p in glob.glob(str(HERE / "**" / "*.md"), recursive=True):
        print("  ", p)

    # 推荐：用 pathlib 的 glob / rglob（API 更现代，返回 Path 对象）
    print("\npathlib 写法：")
    for p in sorted(GLOB_DIR.glob("notes_*.txt")):
        print("  ", p.name)

    # 实用场景：批量处理同前缀文件
    print("\n统计各文件字符数：")
    for p in sorted(GLOB_DIR.glob("notes_*")):
        # len 对字符串数的是字符数（中文 1 字符 = 3 字节），和 ls -l 看到的字节数不同
        size = len(p.read_text(encoding="utf-8"))
        print(f"  {p.name}: {size} 字符")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——notes_0?.* 会匹配几个文件、都是谁？
#    最后一段"字符数"里最大的那个文件是谁？对照上面的输出核对。
# Q2（破坏）：把 L35 的 recursive=True 改成 False 再跑——"递归 **/*.md"
#    那段输出变成什么样了？为什么 ** 不递归就退化成只匹配单层？
# Q3（连接）：01_thread_basics.py 的 HR 主进程要"批量捞简历文件"并发初筛,
#    喂给线程的候选名单正是这样用 glob 先拼出来的。
