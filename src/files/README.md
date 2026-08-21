# 第 9 章 文件 / Files

> 程序的数据不能只活在内存里。本章解决「怎么把文本安全地存到磁盘、再读回来」：
> 先掌握 `with open(...)` 的三种读法和 w/a 三种写模式，再深入文件对象本身
> （read/write/seek/tell），看清"指针"在字节和字符之间的坑。
> 每个文件都是独立的一课，**先读文档、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_reading_writing.py](01_reading_writing.py) | `with open` 自动关闭、三种读法、w/a 三种写模式、encoding 与中文 |
| 02 | [02_file_methods.py](02_file_methods.py) | 文件对象方法 read/write/seek/tell、游标如何移动、字节与字符的坑 |

支撑文件（非编号、被本章示例引用）：[candidates.txt](candidates.txt) 两个示例共读的示例数据文件（被 01/02 读取，勿改）。

## 本章学习目标（学完本章，你应该能…）

1. 不看代码写出 `with open(路径, "r", encoding="utf-8") as f:` 读一个中文文件，
   并说清 with 块相比手动 `open` + `close` 多做了什么。
2. 说出 `read()` / 逐行迭代 / `read_text().splitlines()` 三种读法
   "拿到的对象"各是什么（整段字符串 / 逐行 / 列表），并各说一个适用场景。
3. 解释 w、a、x 三种写模式的差别，并预测：先 w 写一行再 a 写一行，重跑一次脚本后文件里有几行。
4. 回答 seek(10) 再 read(8) 为什么对中文文件不按直觉走
   （提示：seek 按字节、read 按字符，中文 1 字符 = 3 字节），并能指出 tell() 在其中的作用。

## 上一章 / 下一章

- 上一章：[第 8 章 异常 →](../exceptions/README.md)
- 下一章：[第 10 章 补充 →](../additions/README.md)
