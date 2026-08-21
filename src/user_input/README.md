# 第 12 章 用户输入 / User Input

> 基础 12 章的收尾章：前面所有程序的数据都是写死的，本章让程序「开口问人」——
> input() 从终端读输入、把字符串安全地变成数字、getpass 输密码、处理用户直接按
> Ctrl-D 的 EOF。学完这一章，基础篇走完，下一站进入高级篇的线程。
> 每个文件都是独立的一课，**先读代码、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_input.py](01_input.py) | input() 读取终端输入（预设回答模拟交互）、输入永远是字符串 + 先校验再 int()、.strip()、getpass 关闭回显、EOFError 兜底 |

## 本章学习目标（学完本章，你应该能…）

1. 解释「input() 永远返回字符串」对「把输入当数字用」意味着什么，并说出正确顺序
   是「先 strip/校验再 int()」还是「先 int() 再校验」
2. 说清 getpass 与普通 input 的区别（回显），以及为什么用 sys.stdin.isatty()
   判断当前是不是交互终端
3. 说出用户不输入直接按 Ctrl-D（Mac/Linux）时 input() 抛什么异常、标准处理方式是什么

## 上一章 / 下一章

- 上一章：[第 11 章 标准库速览 →](../standard_libraries/README.md)
- 下一章：[高级 · 线程 →](../multithreading_and_multiprocessing/threading/README.md)
