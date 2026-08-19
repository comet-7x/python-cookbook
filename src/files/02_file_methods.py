"""文件 · 文件对象方法

read / readline / seek / tell / 迭代 等底层能力
"""

from pathlib import Path

SAMPLE = Path(__file__).parent / "candidates.txt"


def main() -> None:
    # 文件对象 = 带游标的读写器：指针停在最近一次读到的位置，
    # seek(n) 把指针挪到第 n 个字节，tell() 返回指针当前在第几个字节
    with open(SAMPLE, encoding="utf-8") as f:
        # read(n)：只读 n 个字符（对文本是字符数，对二进制是字节数）
        # 这里"字符" = 每个汉字/字母/空格各算 1 个，不是 10 个汉字
        print(f"read(10) = {f.read(10)!r}")

        # readline()：读一整行（含换行）
        # 接着上次 read(10) 的指针位置读到行尾，所以只剩半行
        print(f"readline() = {f.readline()!r}")

        # 文件指针位置（字节偏移）
        f.seek(0)  # 回到开头
        print(f"开头 tell() = {f.tell()}")
        # 注意：seek 按"字节"定位，read 按"字符"读；
        # 中文 1 字符 = 3 字节，所以 seek(10) 跳过的不是 10 个字符
        f.seek(10)
        print(f"seek(10) 后从 {f.tell()} 继续读: {f.read(8)!r}")

    # for line in f 直接逐行迭代，等价于反复 readline()
    with open(SAMPLE, encoding="utf-8") as f:
        # 文件对象可以直接进 for：每轮自动读一行，读到底自动停
        for line in f:
            print("  遍历行 ->", line.rstrip())

    # 读整篇再处理（适合需要二次解析的场景）
    lines = SAMPLE.read_text(encoding="utf-8").splitlines()
    # 只保留含特定关键词的行（"张" in line = 子串包含判断）
    filtered = [line for line in lines if "张" in line]
    print(f"含「张」的行: {filtered}")


if __name__ == "__main__":
    main()
