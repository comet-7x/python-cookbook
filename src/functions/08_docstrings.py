"""函数 · 文档字符串

docstring 写在函数第一行，可用 inspect 读取

学习目标
  1. 能解释 calculate_score.__doc__ 打印出的文本里为什么带着缩进和
     空行（docstring 存在哪里、原样是什么样），inspect.getdoc 做了
     什么不同的事
  2. 能说出一个函数没有 docstring 时 __doc__ 是什么、help() 会显示什么
  3. 能解释本文件第一、二行文字最终存进了哪个对象的 docstring，
     并一句话说出给类/方法写 docstring 的收益
"""

import inspect  # inspect 是标准库「内省」模块（import 第 7 章细讲）


def calculate_score(gpa: float, interview_rating: int, weights: tuple = (0.4, 0.6)) -> float:
    """计算候选人综合得分。

    按 GPA 与面试评级加权求和。

    Args:
        gpa: 绩点（0~4）。
        interview_rating: 面试评级（0~100）。
        weights: 两者权重，默认 (0.4, 0.6)。

    Returns:
        综合得分（0~100 映射后的浮点数）。
    """
    gpa_norm = gpa / 4 * 100  # 归一化到 0~100
    return gpa_norm * weights[0] + interview_rating * weights[1]


def main() -> None:
    # __doc__ 属性存放 docstring
    # __xxx__ 是 Python「特殊属性/方法」的命名约定，双下划线包起来；
    # __doc__ 存文档字符串；[:40] 是第 3 章的切片，取前 40 字符
    print("函数 __doc__ 前 40 字：")
    # 没写 docstring 的函数 __doc__ 是 None，None 不能切片；
    # `or ""` 兜底：左边为 None（假值）时取右边的空字符串
    print((calculate_score.__doc__ or "")[:40])

    # inspect 模块提供结构化解析
    print("\ninspect.getdoc（已做缩进规整）：")
    print(inspect.getdoc(calculate_score))

    # 类、模块、方法同样适用
    class Interviewer:
        """面试官角色。"""

        def ask(self, question: str):
            """向候选人提问。"""
            return question

    print("\n类 docstring:", inspect.getdoc(Interviewer))
    print("方法 docstring:", inspect.getdoc(Interviewer().ask))

    print("\n当前模块 docstring:", __doc__)


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：「函数 __doc__ 前 40 字」打印出 5 行带缩进的文本；inspect.getdoc 打印
#    的是"缩进被规整过"的版本。你能说出 [:40] 这个切片从哪里截断了吗（数一数字符）？
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L41 的 `__doc__[:40]` 改成 `__doc__`（去掉切片）—— 输出的缩进/空行
#       和 inspect.getdoc 那段比差在哪？谁"原样"存了什么？
#    b. 把 L52 方法 ask 的 docstring `"""向候选人提问。"""` 注释掉 ——
#       「方法 docstring:」从一行字变成什么？（这就是"没写 docstring"的样子）
# Q3（连接）：__doc__ 是特殊属性；和它同族、同样"带双下划线、可运行时读取"的还有
#    __annotations__（注解）与 __name__——后两个分别是
#    functions/09_annotations.py 和 10_decorators.py 反复用到的。
