"""标准库速览 · zlib 数据压缩

DEFLATE 算法：压缩/解压 bytes，常用于缓存、网络传输、文件瘦身
"""

import gzip
import tempfile
import zlib
from pathlib import Path

if __name__ == "__main__":
    # 准备一段"有冗余"的文本（压缩才会有效果；随机数据压不动）
    text = "候选人张三 通过面试 评分 92 面试官 陈工 时间 周二 会议室3号\n" * 50
    raw = text.encode("utf-8")

    # 压缩（9 最快 0 最低压缩比，默认 6）
    compressed = zlib.compress(raw, level=9)
    ratio = len(compressed) / len(raw)
    print(f"原始 {len(raw)} 字节, 压缩后 {len(compressed)} 字节, 压缩率 {ratio:.1%}")

    # 解压还原
    restored = zlib.decompress(compressed).decode("utf-8")
    print(f"还原一致: {restored == text}")

    # 校验：adler32 是一种轻量校验和（非加密哈希）
    print(f"adler32 校验和: {zlib.adler32(raw) & 0xFFFFFFFF:#010x}")

    # gzip 模块是 zlib 的"文件级"封装（带文件头，能处理流式大文件）
    gz_path = Path(tempfile.gettempdir()) / "demo.txt.gz"
    with gzip.open(gz_path, "wb") as f:
        f.write(raw)
    with gzip.open(gz_path, "rb") as f:
        print(f"gzip 文件读回 {len(f.read())} 字节")
