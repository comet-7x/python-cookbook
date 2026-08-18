"""文件 · 文件对象方法

read / readline / seek / tell / 迭代 等底层能力
"""

from pathlib import Path

SAMPLE = Path(__file__).parent / "candidates.txt"


def main() -> None:
    with open(SAMPLE, encoding="utf-8") as f:
        # read(n)：只读 n 个字符（对文本是字符数，对二进制是字节数）
        print(f"read(10) = {f.read(10)!r}")

        # readline()：读一整行（含换行）
        print(f"readline() = {f.readline()!r}")

        # 文件指针位置（字节偏移）
        f.seek(0)  # 回到开头
        print(f"开头 tell() = {f.tell()}")
        f.seek(10)
        print(f"seek(10) 后从 {f.tell()} 继续读: {f.read(8)!r}")

    # 迭代器协议：最优雅的逐行方式
    with open(SAMPLE, encoding="utf-8") as f:
        for line in f:
            print("  遍历行 ->", line.rstrip())

    # 读整篇再处理（适合需要二次解析的场景）
    lines = SAMPLE.read_text(encoding="utf-8").splitlines()
    # 只保留含特定关键词的行
    filtered = [line for line in lines if "张" in line]
    print(f"含「张」的行: {filtered}")


if __name__ == "__main__":
    main()
