"""函数 · 任意参数

*args 收集位置参数、**kwargs 收集关键字参数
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
