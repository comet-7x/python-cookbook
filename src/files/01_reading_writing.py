"""文件 · 读写文件

open 模式、with 自动关闭、文本/二进制、读示例数据
"""

import tempfile
from pathlib import Path

# 示例数据文件位于本章节目录
SAMPLE = Path(__file__).parent / "candidates.txt"


def read_sample(path: Path) -> list[str]:
    """演示三种常见读法。"""
    # 一次性读成字符串
    with open(path, encoding="utf-8") as f:
        text = f.read()
    print("--- f.read() 全部 ---")
    print(text.strip())

    # 逐行读（最常用，内存友好）
    with open(path, encoding="utf-8") as f:
        print("--- 逐行 ---")
        for line_no, line in enumerate(f, 1):
            print(f"  {line_no}: {line.rstrip()}")

    # 读成列表（strip 掉末尾换行）
    lines = SAMPLE.read_text(encoding="utf-8").splitlines()
    print(f"共 {len(lines)} 行, 首行 = {lines[0]!r}")


def write_demo(path: Path) -> None:
    """写文件：w 覆盖 / a 追加 / x 新建(已存在报错)。"""
    with open(path, "w", encoding="utf-8") as f:
        f.write("第一行：今日已面 5 人\n")
    with open(path, "a", encoding="utf-8") as f:
        f.write("第二行：待面 3 人\n")

    print(f"--- {path.name} 内容 ---")
    print(path.read_text(encoding="utf-8"))


def main() -> None:
    read_sample(SAMPLE)
    # 写演示放到系统临时目录，避免污染仓库
    write_demo(Path(tempfile.gettempdir()) / "python_cookbook_daily_report.txt")
    # 二进制读（如图片、pdf）：以 "rb" 打开拿 bytes
    with open(SAMPLE, "rb") as f:
        raw = f.read(4)
    print(f"前 4 个字节: {raw!r}，解码: {raw.decode('utf-8', errors='replace')!r}")


if __name__ == "__main__":
    main()
