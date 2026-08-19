"""入门 · 变量

变量 = 给一个值起个名字，以后用名字去取这个值。
注意：代码里的 `=` 不是“相等”，而是“把右边的值放进左边的名字里”。
本文件演示：命名规则、各种赋值写法、变量与类型的关系。
"""

# 变量无需声明类型，赋值即创建
name = "张三"
age = 25
score = 88
# f 开头的字符串里，{名字} 会被自动替换成变量的值，叫 f-string
print(f"{name}: {age} 岁, 成绩 {score}")  # 张三: 25 岁, 成绩 88

# 动态类型：变量的名字今天装数字、明天装文字都行，Python 不限制
value = 42
# type() 可查询一个值是什么类型，输出形如 <class 'int'>
# class 是第 6 章的概念，现在看到整串即可
print(f"value = {value}, type = {type(value)}")  # value = 42, type = <class 'int'>
value = "changed to str"
print(f"value = {value}, type = {type(value)}")  # value = changed to str, type = <class 'str'>

# 命名规则：
# - 只能以字母或下划线开头，可含数字（age OK, 2age / my-var 报错）
# - 区分大小写（Age 和 AGE 是不同变量）
# - 保留字（if / for / class ...）是语言自己占用的词，不能拿来当名字
# 官方风格指南（PEP 8）建议变量用小写下划线 style（snake_case）
# （报错 = 程序出错，终端会打印一段错误信息，照着信息排查即可）
person_id = 1024
MAX_RETRY = 3  # 常量 = 约定上不再改的变量，Python 靠全大写名字提醒
print(f"第 {person_id} 号记录, 最多重试 {MAX_RETRY} 次")  # 第 1024 号记录, 最多重试 3 次

# 多变量赋值：左右按顺序一一对应，个数必须相同
a, b, c = 1, 2, 3
print(f"a={a} b={b} c={c}")  # a=1 b=2 c=3

# 交换两个变量：先把右边两个值都读出来，再分别放进 a 和 b，所以不用临时变量
a, b = b, a
print(f"交换后 a={a} b={b}")  # 交换后 a=2 b=1

# 两个名字指向同一个值，之后只改 x
x = y = 10
x = 20  # 重新赋值只改 x 这个名字指向的新值，y 的名字没动
print(f"x={x} y={y}")  # x=20 y=10


if __name__ == "__main__":
    print("04_variables 演示完成")  # 本块只在“直接运行”时执行，见 03_python_syntax.md
