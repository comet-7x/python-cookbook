"""标准库速览 · zlib 数据压缩

DEFLATE = 用更短的编码表示重复内容（无损压缩），重复多的文本压得特别小。
压缩/解压 bytes，常用于缓存、网络传输、文件瘦身

学习目标
  1. 能解释"无损压缩"：解压后必须逐字节一致，脚本哪行在验证这一点
  2. 能预测：重复度高的文本压缩率大概多少，随机/已压缩的数据还压得动吗
  3. 能说出 adler32 校验和用来干什么、不是什么（提示：和 md5/sha 比）
  4. 能说出 gzip 模块和 zlib.compress 的分工：一个文件级一个数据级
"""

import gzip
import tempfile
import zlib
from pathlib import Path

if __name__ == "__main__":
    # 准备一段"有冗余"的文本（压缩才会有效果；随机数据压不动）
    text = "候选人张三 通过面试 评分 92 面试官 陈工 时间 周二 会议室3号\n" * 50
    raw = text.encode("utf-8")

    # 压缩（level 0~9：0 最快但压缩比最低，9 最慢但压缩比最高，默认 6）
    compressed = zlib.compress(raw, level=9)
    ratio = len(compressed) / len(raw)
    print(f"原始 {len(raw)} 字节, 压缩后 {len(compressed)} 字节, 压缩率 {ratio:.1%}")

    # 解压还原
    restored = zlib.decompress(compressed).decode("utf-8")
    print(f"还原一致: {restored == text}")

    # 校验：adler32 是一种轻量校验和 = 用来发现数据是否被改动的小数字（非加密哈希）
    checksum = zlib.adler32(raw) & 0xFFFFFFFF  # 取低 32 位（保证是正数）
    print(f"adler32 校验和: {checksum:#010x}")  # 格式码：十六进制、带 0x 前缀、补零到 10 位

    # gzip 模块是 zlib 的"文件级"封装（带文件头，能处理流式大文件）
    gz_path = Path(tempfile.gettempdir()) / "demo.txt.gz"
    # wb：b = 二进制模式，直接读写 bytes（压缩数据是字节不是文本，必须 b）
    with gzip.open(gz_path, "wb") as f:
        f.write(raw)
    with gzip.open(gz_path, "rb") as f:
        print(f"gzip 文件读回 {len(f.read())} 字节")

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——4200 字节的文本压缩后是几十字节还是几百？
#    "gzip 文件读回 N 字节"的 N 和 4200 相等吗？gzip 存的是压缩后的数据吗？
# Q2（破坏）：把 L24 的 level=9 改成 level=0 再跑——压缩后字节数变多还是
#    变少？压缩率会超过 100% 吗？"还原一致"还是 True 吗？
# Q3（连接）：01_thread_basics.py 的 daemon 导出线程在"生成报告"，
#    报告体积大时先 zlib 压缩再传，就是这条数据链路的下游。
