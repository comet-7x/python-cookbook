# 第 5 章 函数 / Functions

> 从「把一段代码包起来重复用」出发，一路走到「把函数当参数传」：
> 定义、作用域、四类参数、lambda、文档与注解，最后是装饰器——
> Python「函数即对象」思想的集中体现。学完这一章，
> 你能读懂任意带 `@decorator` 的函数，并自己写出 `@retry` 这类装饰器。
> 每个文件都是独立的一课，**先读文档、再跑代码、跑完答文末三题**（见「学习闭环」）。

## 本章文件清单（按编号顺序读）

| 编号 | 文件 | 你将学到 |
| ---- | ---- | -------- |
| 01 | [01_definition.py](01_definition.py) | `def` 与 `return`：函数体何时执行、不写 return 返回什么、多返回值与解包 |
| 02 | [02_scopes.py](02_scopes.py) | LEGB 作用域查找顺序、`global` / `nonlocal` 各指向哪一层、闭包如何"记住"外层变量 |
| 03 | [03_default_arguments.py](03_default_arguments.py) | 默认值何时被计算、可变默认值（`list`/`dict`）的共享陷阱与惯用修复 |
| 04 | [04_keyword_arguments.py](04_keyword_arguments.py) | 按名传参、位置/关键字混排规则、`*` 强制关键字参数 |
| 05 | [05_arbitrary_arguments.py](05_arbitrary_arguments.py) | `*args` / `**kwargs` 各收集什么、参数列表的固定顺序、`fn(*args, **kwargs)` 转发 |
| 06 | [06_unpacking_arguments.py](06_unpacking_arguments.py) | 调用时用 `*` 解包序列、`**` 解包字典、`{**a, **b}` 合并时重复键谁赢 |
| 07 | [07_lambda_expressions.py](07_lambda_expressions.py) | lambda 一行单表达式的限制、`sorted(key=...)` 里 lambda 的角色、`filter` / `map` |
| 08 | [08_docstrings.py](08_docstrings.py) | docstring 写在哪、`__doc__` 与 `inspect.getdoc` 的差异、`help()` 依赖什么 |
| 09 | [09_annotations.py](09_annotations.py) | 类型注解在运行时不被强制、`__annotations__` 里存的是什么、手动校验怎么写 |
| 10 | [10_decorators.py](10_decorators.py) | 装饰器本质是"接收函数、返回新函数"，`@` 只是语法糖、带参装饰器三层顺序、`functools.wraps` |

## 本章学习目标（学完本章，你应该能…）

1. 不看代码解释「调用处先写的位置参数 + 后写的关键字参数」如何被函数接收，
   并说出 `*args` 收进来的是 tuple 还是 list、默认列表为什么要在函数里判 `None`
2. 解释一段嵌套函数里赋值语句会落在哪一层变量上（LEGB 与"赋值即局部"规则），
   并预测删掉 `nonlocal` 一行会报什么错
3. 把 `@trace` 改写成等价的 `score = trace(score)` 并说清：被装饰后
   `score(50)` 实际执行的是谁、不加 `@functools.wraps` 时 `score.__name__` 会变成什么
4. 读懂并改一个带参装饰器 `@retry(times=3)`，按执行顺序复述三层嵌套
   （装饰器工厂 → 装饰器 → 包装函数）各自拿到什么
5. 说清类型注解"为什么拦不住"传错类型的调用，`__annotations__` 里存的键值是什么，
   以及注解、docstring、lambda 分别服务于"给谁看/给谁用"

## 上一章 / 下一章

- 上一章：[第 4 章 控制流 →](../control_flow/README.md)
- 下一章：[第 6 章 类 →](../classes/README.md)
