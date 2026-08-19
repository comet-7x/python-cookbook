"""标准库速览 · JSON 序列化

序列化 = 把内存里的对象变成可存储/可传输的文本（这里是 JSON 文本）；反过来叫反序列化。
Python 对象 <-> JSON 字符串/文件 互转，以及 default 钩子
"""

import json
import tempfile
from datetime import datetime
from pathlib import Path


class Candidate:
    def __init__(self, name: str, score: float):
        self.name = name
        self.score = score


# 机制：你只管写「收到不认识的对象时返回什么」，真正调用它的是 json 库
# （它把对象作为参数传回来，所以叫「钩子」）
def json_default(obj):
    """default 钩子：遇到 JSON 不认识的对象时回调，返回可序列化的表示。"""
    if isinstance(obj, Candidate):
        return {"name": obj.name, "score": obj.score}
    if isinstance(obj, datetime):
        return obj.isoformat()  # 转成 '2026-03-15T14:30:00' 这样的 ISO 格式文本（第 5 章见过用法）
    if isinstance(obj, Path):
        return str(obj)
    raise TypeError(f"对象无法序列化: {obj!r} ({type(obj).__name__})")


if __name__ == "__main__":
    # 1. 基础互转：dict <-> JSON 字符串
    resume = {
        "name": "张三",
        "gpa": 3.8,
        "skills": ["Python", "SQL"],
        "passed": True,
    }
    # 默认会把中文转成 \uXXXX 转义，ensure_ascii=False 让中文原样输出
    text = json.dumps(resume, ensure_ascii=False, indent=2)
    print("dict -> JSON:")
    print(text)
    print("JSON -> dict:", json.loads(text))

    # 2. 与文件互转（写入系统临时目录，避免污染仓库）
    scratch = Path(tempfile.gettempdir()) / "python_cookbook_resume.json"
    with open(scratch, "w", encoding="utf-8") as f:
        json.dump(resume, f, ensure_ascii=False, indent=2)
    with open(scratch, encoding="utf-8") as f:
        print("从文件读回:", json.load(f)["name"])

    # 3. 类型对照（Python -> JSON）
    print("\n类型映射:")
    print(f"  int/float -> number: {json.dumps(3.14)}")
    print(f"  bool -> true/false : {json.dumps(True)}")
    print(f"  None -> null       : {json.dumps(None)}")
    print(f"  list -> array      : {json.dumps([1, 2])}")
    print(f"  dict -> object     : {json.dumps({'a': 1})}")

    # 4. JSON 不认识的自定义对象 / datetime / Path：用 default 钩子
    data = {
        "candidate": Candidate("李四", 92.5),
        "scheduled_at": datetime(2026, 3, 15, 14, 30),
        "file": Path("/tmp/resume.pdf"),
    }
    print("\n用 default 钩子序列化自定义对象：")
    print(json.dumps(data, ensure_ascii=False, indent=2, default=json_default))

    # 不传 default 时直接抛错：
    try:
        json.dumps(data)
    except TypeError as e:
        print(f"\n不传 default 时: TypeError: {e}")
