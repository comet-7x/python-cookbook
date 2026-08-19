"""函数 · 文档字符串

docstring 写在函数第一行，可用 inspect 读取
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
    print(calculate_score.__doc__[:40])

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
