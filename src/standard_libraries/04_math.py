"""标准库速览 · 数学

math（精确）/ random（随机）/ statistics（统计）
"""

import math
import random
import statistics

if __name__ == "__main__":
    # math：确定性数学函数
    samples = [88, 92, 76, 95]
    print(f"均值/中位数: {statistics.mean(samples)}, {statistics.median(samples)}")
    print(f"标准差: {statistics.stdev(samples):.2f}")
    print(f"sqrt(2) = {math.sqrt(2):.5f}")
    print(f"pi = {math.pi}, e = {math.e}")
    print(f"floor(1.9)={math.floor(1.9)}, ceil(1.1)={math.ceil(1.1)}, trunc(1.9)={math.trunc(1.9)}")
    print(f"log10(1000) = {math.log10(1000)}")
    print(f"inf / nan: {math.isinf(math.inf)}, {math.isnan(math.nan)}")

    # random：伪随机（非加密安全）
    random.seed(42)  # 固定种子 -> 结果可复现（调试/教学用）
    print(f"整数 [1,6]: {random.randint(1, 6)}")
    print(f"浮点 [0,1): {random.random():.4f}")
    pool = ["A面", "B面", "C面"]
    print(f"随机选一个面试官: {random.choice(pool)}")
    shuffled = list(range(5))
    random.shuffle(shuffled)
    print(f"洗牌: {shuffled}")

    # 注意区分：
    # random 用 Mersenne Twister 算法，速度快、可复现，但不安全
    # 密码/Token/抽奖等安全场景要用 secrets 模块
