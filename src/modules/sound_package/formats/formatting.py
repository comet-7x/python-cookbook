"""音频格式转换模块：演示"模块里放可复用的纯函数"。"""


def to_wav(name: str) -> str:
    """把文件名归一化为 .wav（纯函数，无副作用，便于测试）。"""
    base = name.rsplit(".", 1)[0] if "." in name else name
    return f"{base}.wav"
