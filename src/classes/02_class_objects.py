"""类 · 类对象

类属性：属于"类本身"，被所有实例共享

学习目标
  1. 能解释 r1.building 为什么能读到值（r1 自己的 __dict__ 里并没有它）
  2. 能预测并解释：从类改 capacity 后两个实例打印什么；从 r1 改 capacity
     后两个实例又打印什么（6 6 → 8 6 各自的原因）
  3. 能解释为什么 r1 单独改完，`"capacity" in InterviewRoom.__dict__`
     仍是 True 且值还是 6
  4. 能用 __dict__ 验证"r1 的 capacity 到底存在谁身上"
"""


class InterviewRoom:
    """一间面试室：room_no 是实例属性，capacity 是类属性（整间室的规格）。"""

    building = "A座"  # 类属性 1：所有面试室共用同一大楼（所有实例默认共用同一个值；从实例改只改到该实例，下面演示）
    capacity = 4  # 类属性 2：标准容纳人数


def main() -> None:
    r1 = InterviewRoom()
    r2 = InterviewRoom()

    # 类属性可以直接从类上读，也可以从实例上读
    print(InterviewRoom.building)
    print(r1.building)  # 实例没有自己的 building，向上找到类的

    # 关键区别：从"类"改类属性 → 所有实例感知；
    # 从"实例"改 → 实例上出现了同名的新属性，从此 r1 查 capacity 先查到自己的，"盖住"了类里那个
    InterviewRoom.capacity = 6
    print("改类属性后:", r1.capacity, r2.capacity)  # 6 6

    r1.capacity = 8  # 实际是给 r1 造了实例属性
    print("r1 单独改:", r1.capacity, r2.capacity)  # 8 6
    # 对象.__dict__ 是个字典，存这个对象"自己的"属性名 → 值
    print("r1 自己的属性:", "capacity" in r1.__dict__)  # True
    print("类上的没动:", "capacity" in InterviewRoom.__dict__)  # True（值是 6）


if __name__ == "__main__":
    main()

# ═══════════ 运行后思考（答案都在上面的输出里，2 分钟） ═══════════
# Q1（预测）：运行前，能否说出 `改类属性后:` 与 `r1 单独改:` 两行各打印
#    什么？对照输出核对 6 6 → 8 6，并说出为什么只变了左边的数字。
# Q2（破坏）：把 L32 的 `InterviewRoom.capacity = 6` 注释掉再跑：
#    `改类属性后:` 变成什么？（提示：capacity 从没被改过，还是类上的初始值）
# Q3（连接）：8 6 的本质是"实例属性盖住类属性"，下一节 03_instance_objects.py
#    的 self.name/self.rounds 全是挂在实例上、各管各的，看独立状态怎么建。
