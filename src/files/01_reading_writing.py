"""文件 · 读写文件

open 模式、with 自动关闭、文本/二进制、读示例数据

学习目标
  1. 能说出 with open(...) as f 相比手动 open + close 多做了什么（块结束自动
     关闭），并回答：不写 encoding="utf-8" 读中文可能出什么问题
  2. 能分别说出 read() / 逐行迭代 / read_text()+splitlines() 三种读法
     "拿到的对象"各是什么（整段字符串 / 逐行 / 列表）
  3. 能解释 w、a、x 三种写模式的差别，并预测：先 w 写一行、再 a 写一行，
     重跑一次脚本文件里会有几行内容
  4. 能读懂 "前 4 个字节" 那行输出：为什么 b'\xe8\xbf\x99\xe6' 解码后是
     带 ? 的 '这?'（提示：中文字符在 utf-8 里占 3 个字节，第 4 个字节把它截断）
"""

import tempfile
from pathlib import Path

# 先认识"文件对象"：
# 1. 文件在磁盘上就是一串字节，读文本要先按编码（encoding）把字节翻译成文字
# 2. open() 返回一个"文件对象"，它内部带一个读写位置游标，读多少游标就走多少
# 3. with open(...) as f: 块开始时打开文件、块结束时自动关闭，不用手动 f.close()

# __file__ 是本脚本自己的路径，.parent 是它所在文件夹；
# 这样在哪个目录运行都能找到同目录的 candidates.txt
SAMPLE = Path(__file__).parent / "candidates.txt"


def read_sample(path: Path) -> list[str]:
    """演示三种常见读法。"""
    # 一次性读成字符串
    with open(
        path, encoding="utf-8"
    ) as f:  # 编码 = 告诉 Python 文件里的文字按什么规则存/读；中文用 utf-8，不写可能乱码
        text = f.read()  # 不带参数 = 读到文件末尾，拿到一整段字符串（不是逐行的）
    print("--- f.read() 全部 ---")
    print(text.strip())

    # 逐行读（最常用，内存友好）
    with open(path, encoding="utf-8") as f:
        print("--- 逐行 ---")
        for line_no, line in enumerate(f, 1):
            # 每行结尾自带换行符 \n，rstrip() 去掉它，否则每行会多空一行
            print(f"  {line_no}: {line.rstrip()}")

    # 读成列表（strip 掉末尾换行）
    # Path.read_text() 是"不手动 open"的读法，返回字符串；splitlines() 按换行切成列表
    lines = SAMPLE.read_text(encoding="utf-8").splitlines()
    # {x!r} 用 repr 显示：能看到引号和隐藏字符
    print(f"共 {len(lines)} 行, 首行 = {lines[0]!r}")
    return lines  # 函数签名承诺了 -> list[str]，就得真把它交出去（本例调用方没用，但契约要守）


def write_demo(path: Path) -> None:
    """写文件：w 覆盖 / a 追加 / x 新建(已存在报错)。"""
    # w = 覆盖（先清空原文件，所以重跑脚本内容不会翻倍）；a = 追加（保留原内容往后写）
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
    # rb = 按字节读，返回 bytes；decode 把字节翻回文字
    # 这里读 4 个字节正好把一个中文字（3 字节）截断，decode 用 ? 补位，所以输出带 ?
    with open(SAMPLE, "rb") as f:
        raw = f.read(4)
    print(f"前 4 个字节: {raw!r}，解码: {raw.decode('utf-8', errors='replace')!r}")


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前你能预测"前 4 个字节"那一行会打印成什么吗？
#    b'\xe8\xbf\x99\xe6' 解码成 '这?' —— 为什么中文字会被截断、补出个 ?
# Q2（破坏）：把 L59 的 "a" 改成 "w" 再跑，"内容"里少了几行？为什么
#    只剩"第二行"？（提示：w 是"覆盖"，第二次 open 会把上一行清掉）
# Q3（连接）：这里用 Path 写死读一个文件；若目录下有一堆
#    report_*.txt 想逐个读呢？通配符批量找文件见
#    standard_libraries/02_glob.py，它返回的是 list 还是 str？
