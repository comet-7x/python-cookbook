"""标准库速览 · 数学

math（结果确定）/ random（伪随机）/ statistics（统计）

学习目标
  1. 能解释 floor/ceil/trunc 对正小数各自怎么取整，并用 1.9 / 1.1 验证
  2. 能说出 random.seed(42) 后"结果可复现"是什么意思，复现依赖什么前提
  3. 能说出 random 和 secrets 各适合什么场景，为什么密码不能用 random
  4. 能解释 stdev 和 mean 一个描述"集中"一个描述"离散"，各回答什么问题
"""

import math
import random
import secrets
import statistics

if __name__ == "__main__":
    # math：结果确定（同样输入永远同样结果），对照 random 的随机
    samples = [88, 92, 76, 95]
    # 中位数 = 排序后中间那个；标准差 = 数据离散程度（stdev 是样本标准差；数学概念，这里只演示怎么调）
    print(f"均值/中位数: {statistics.mean(samples)}, {statistics.median(samples)}")
    print(f"标准差: {statistics.stdev(samples):.2f}")
    print(f"sqrt(2) = {math.sqrt(2):.5f}")
    print(f"pi = {math.pi}, e = {math.e}")
    print(f"floor(1.9)={math.floor(1.9)}, ceil(1.1)={math.ceil(1.1)}, trunc(1.9)={math.trunc(1.9)}")
    print(f"log10(1000) = {math.log10(1000)}")
    print(f"inf / nan: {math.isinf(math.inf)}, {math.isnan(math.nan)}")

    # random：伪随机 = 用固定算法生成的「看起来随机」，能预测出来，不能用于密码
    random.seed(42)  # 固定种子 -> 结果可复现（调试/教学用）
    print(f"整数 [1,6]: {random.randint(1, 6)}")
    print(f"浮点 [0,1): {random.random():.4f}")
    pool = ["A面", "B面", "C面"]
    print(f"随机选一个面试官: {random.choice(pool)}")
    shuffled = list(range(5))
    random.shuffle(shuffled)
    print(f"洗牌: {shuffled}")

    # 注意区分：random 用 Mersenne Twister 算法，速度快、可复现，但不安全
    # 密码/Token/抽奖等安全场景要用 secrets 模块（真随机、不可预测）：
    print("安全场景用 secrets:", secrets.token_hex(4))  # 每次不同的随机 hex

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前预测——seed(42) 后"整数 [1,6]"会打印几？
#    "洗牌"那行 [3, 4, 0, 1, 2] 换台电脑再跑还是这个顺序吗？为什么？
# Q2（破坏）：把 L30 的 random.seed(42) 改成 random.seed(7) 再跑——
#    "整数 [1,6]""洗牌"输出变了吗？最后 secrets 那行变了吗？为什么不同？
# Q3（连接）：01_thread_basics.py 的初筛线程各自 sleep 2s/1s 模拟耗时，
#    想模拟"耗时随机波动"就可以用 random.random() 生成随机秒数。
