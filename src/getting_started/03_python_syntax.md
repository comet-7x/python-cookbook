# Python 基本语法

## 代码怎么执行

Python 是解释型语言，三种常见运行方式：

```bash
python script.py        # 脚本文件执行（本项目所有示例的用法）
python                  # 交互式 REPL，写一行执行一行
python -c 'print(1+1)'  # 直接执行一行代码
```

> `script.py` 中只有 `if __name__ == "__main__":` 内的代码在"被直接运行"时执行；
> 文件被其他模块 import 时该块不执行。这是"脚本/模块两用"的标准约定。

## 缩进即语法

Python 用**缩进**划分代码块，而不是大括号或关键字：

```python
if 1 + 1 == 2:
    print("正确")  # 属于 if 块
print("外面")  # 不属于 if 块
```

- 同块缩进必须一致，官方惯例 **4 个空格**（本仓库用 ruff format 统一）。
- 缩进不一致直接抛 `IndentationError`——这是新手报错重灾区。

## 注释

```python
x = 42  # 行注释：写在语句末尾
# 单行注释：整行

"""多行注释通常用 docstring（文档字符串）形式，
用于描述模块或函数的用途，可被 inspect.getdoc() 读取。"""
```

## 语句与表达式

- 一般一条语句占一行，反斜杠 `\` 可续行
- 括号 `()`、`[]`、`{}` 内可自由换行，无需反斜杠
- 分号 `;` 可拼接语句，但官方风格（PEP 8）不建议

## 参考

- [Basic Logic（官方教程）](https://docs.python.org/3/tutorial/controlflow.html#basic-logic)
- [PEP 8 风格指南](https://peps.python.org/pep-0008/)
