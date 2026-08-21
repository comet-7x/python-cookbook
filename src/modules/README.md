# 第 7 章 模块 / Modules

> 前面的示例都是"一个文件一个世界"。真实项目要把代码拆成多个文件复用：
> 本章讲"把别人的（或自己的另一个）`.py` 拿来用"（模块），
> 再进一步把一堆 `.py` 装进文件夹组织起来（包）。
> 学完这一章，你能独立拆分项目结构，并说清 `import` 时 Python 到底去哪里找文件。
> 每个文件都是独立的一课，**先读文档、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_modules.py](01_modules.py) | `import` 的几种形态、模块只执行一次（`sys.modules` 缓存）、`__name__`/`__file__` |
| 02 | [02_packages.py](02_packages.py) | 包 = 文件夹 + `__init__.py`、点路径逐层 import、re-export 与 `__all__` |

支撑文件（非编号、被本章示例引用）：
- [fibonacci_module.py](fibonacci_module.py)：被 01_modules.py import 的示例模块（本身可直接运行）
- [sound_package/](sound_package/)：被 02_packages.py import 的示例包（含子包 effects/ 与 formats/）

## 本章学习目标（学完本章，你应该能…）

1. 说出 `import X` 时 Python 沿哪些路径寻找 `X.py`，并解释为什么示例模块必须与脚本放同一目录
2. 解释同一个模块 `import` 三次（含 `as` 别名）顶层代码执行了几次，`sys.modules` 缓存起了什么作用
3. 说清被直接运行的文件与被 import 的模块在 `__name__` 上的区别，`__file__` 里存的是什么
4. 解释 `import sound_package.formats.formatting` 时 Python 逐层查找了什么，`__init__.py` 的 re-export 与 `__all__` 各自控制什么

## 上一章 / 下一章

- 上一章：[第 6 章 类 →](../classes/README.md)
- 下一章：[第 8 章 异常 →](../exceptions/README.md)
