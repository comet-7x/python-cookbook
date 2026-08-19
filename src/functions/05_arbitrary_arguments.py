"""函数 · 任意参数

*args 收集位置参数、**kwargs 收集关键字参数

学习目标
  1. 能解释 interview() 参数列表 `name, *skills, level, **extra` 里
     各段分别收集哪些实参，以及为什么顺序必须是 普通→*args→仅关键字→**kwargs
  2. 能说清 skills 在函数内是什么类型（不是 list，是……），
     以及 `list(skills)` 这一行只是做什么
  3. 能解释 log_call 收到的 schedule 调用，args 与 kwargs 各装了什么，
     并一句话说出 `fn(*args, **kwargs)` 这行转发的作用
"""


def interview(name: str, *skills: str, level: str = "初级", **extra) -> str:
    # 参数顺序约定：普通 → *args → 仅关键字 → **kwargs
    info = f"{name}({level}) 技能={list(skills)}"  # 仅为打印好看转成列表，skills 本身是元组
    if extra:
        info += f" 附加={extra}"
    return info


def main() -> None:
    print(interview("张三", "Python", "SQL"))
    print(interview("李四", "K8s", "Docker", "Go", level="资深", location="杭州"))

    # args 是元组、kwargs 是 dict，可继续用
    def dump(*args, **kwargs):
        print(f"args 类型: {type(args)}, kwargs 类型: {type(kwargs)}")
        print("解包位置:", *args)
        print("解包关键字:", kwargs)

    dump(1, 2, 3, key="候选人池", size=120)

    # 实战：装饰器、日志包装经常需要原样转发全部参数
    # 函数也能像值一样被传进来传出去：log_call 收到一个函数 fn，返回一个新函数 wrapper；
    # 下面的 @log_call 是装饰器（10_decorators 主题），先感受它长什么样
    def log_call(fn):
        def wrapper(*args, **kwargs):
            print(f"  [调用] {fn.__name__} args={args} kwargs={kwargs}")
            return fn(*args, **kwargs)

        return wrapper

    @log_call
    def schedule(room, date="今天"):
        return f"{room} 已排 {date}"

    schedule("3号会议室", "周五下午")


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：interview("李四", "K8s", "Docker", "Go", level="资深", location="杭州")
#    运行前你能说出 skills 和 extra 各装了什么吗？（skills 是元组，extra 是字典）
# Q2（破坏）：改完再跑，回答两个小问：
#    a. 把 L15 定义里的 `*skills` 改成 `skills`（去掉星号）—— 第一行输出
#       「张三(SQL) 技能=['P', 'y', 't', 'h', 'o', 'n']」说明了什么？（字符串被逐字符迭代）
#    b. 把 L33 的 `dump(1, 2, 3, key="候选人池", size=120)` 改成 `dump(1, 2, 3)`
#       —— 「解包关键字:」从 {'key': '候选人池', 'size': 120} 变成什么？
# Q3（连接）：`fn(*args, **kwargs)` 把收到的参数再原样"拆回去"传给别人——
#    调用处的 * / ** 解包语法正是 functions/06_unpacking_arguments.py 的主题。
