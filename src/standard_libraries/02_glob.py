"""标准库速览 · glob 文件通配

用 shell 风格的通配符（* ? [abc]）批量匹配文件
"""

import glob
from pathlib import Path

# 示例文件位于本章节目录的 glob_files/
HERE = Path(__file__).parent
GLOB_DIR = HERE / "glob_files"


def main() -> None:
    # 基本用法：返回匹配路径的列表
    pattern = str(GLOB_DIR / "notes_*.txt")
    found = glob.glob(pattern)
    print(f"匹配 {pattern!r}:")
    for p in found:
        print("  ", p)

    # ? 匹配单个字符
    print("\n单个字符通配 notes_0?.* ：")
    for p in glob.glob(str(GLOB_DIR / "notes_0?.*")):
        print("  ", p)

    # ** 递归（需 recursive=True）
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
        size = len(p.read_text(encoding="utf-8"))
        print(f"  {p.name}: {size} 字符")


if __name__ == "__main__":
    main()
