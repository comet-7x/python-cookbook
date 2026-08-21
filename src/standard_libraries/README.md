# 第 11 章 标准库速览 / Standard Libraries

> 速览 Python 自带的「现成轮子」：json / glob / re / math / datetime / zlib
> 六个高频模块，覆盖「存对象、找文件、匹配模式、做计算、算日期、压数据」六类刚需。
> 学完这一章，这些场景你不用再上网找方案，直接从标准库里挑。
> 每个文件都是独立的一课，**先读文档、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_json.py](01_json.py) | Python 对象 ↔ JSON 互转：dumps/loads/dump/load 方向辨析、default 钩子、ensure_ascii |
| 02 | [02_glob.py](02_glob.py) | shell 风格通配符 `*` `?` `[abc]` 批量匹配文件，`**` 递归与 `recursive=True` 的关系 |
| 03 | [03_re.py](03_re.py) | 正则核心函数 search/match/findall/sub（符号密度全章最高，先读文件头符号速查再上代码） |
| 04 | [04_math.py](04_math.py) | math（结果确定）/ random（伪随机）/ statistics（统计）三模块速览与分工 |
| 05 | [05_datetime.py](05_datetime.py) | date / time / datetime / timedelta 四大类：strftime/strptime 文本互转、日期运算 |
| 06 | [06_zlib.py](06_zlib.py) | DEFLATE 无损压缩 bytes、adler32 校验和、gzip 与 zlib 「文件级 vs 数据级」的分工 |

支撑文件（非编号、被本章示例引用）：[glob_files/](glob_files/)
——02_glob.py 用的示例文件目录（`notes_01.txt` / `notes_02.txt` / `notes_03.md`）。

## 本章学习目标（学完本章，你应该能…）

  1. 给「把对象存成文本、批量找文件、在字符串里找模式、做数学运算、算截止日、给数据瘦身」
     六个场景各说出标准库的第一选择模块名，并说出它在哪个编号文件里
  2. 不看代码说出 dumps/loads/dump/load 四个词各是序列化还是反序列化、
     和字符串打交道用哪两个，并预测不给 default 时 dumps 自定义对象会报什么错
  3. 找到 [03_re.py](03_re.py) 文件头的符号速查表，用其中的符号独立写出一个
     「找邮箱」或「打码手机号」的 findall/sub 模式
  4. 解释 random 和 secrets 的分工（为什么密码不能用 random）、
     zlib「无损压缩」的校验方法，以及 adler32 校验和能防什么、不能防什么

## 上一章 / 下一章

- 上一章：[第 10 章 补充 →](../additions/README.md)
- 下一章：[第 12 章 用户输入 →](../user_input/README.md)
