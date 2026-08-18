"""类 · 类对象

类属性：属于"类本身"，被所有实例共享
"""


class InterviewRoom:
    """一间面试室：room_no 是实例属性，capacity 是类属性（整间室的规格）。"""

    building = "A座"  # 类属性 1：所有面试室共用同一大楼（读时共享）
    capacity = 4  # 类属性 2：标准容纳人数


def main() -> None:
    r1 = InterviewRoom()
    r2 = InterviewRoom()

    # 类属性可以直接从类上读，也可以从实例上读
    print(InterviewRoom.building)
    print(r1.building)  # 实例没有自己的 building，向上找到类的

    # 关键区别：从"类"改类属性 → 所有实例感知；
    # 从"实例"改 → 只是给该实例挂了个同名属性，遮蔽了类属性
    InterviewRoom.capacity = 6
    print("改类属性后:", r1.capacity, r2.capacity)  # 6 6

    r1.capacity = 8  # 实际是给 r1 造了实例属性
    print("r1 单独改:", r1.capacity, r2.capacity)  # 8 6
    print("r1 自己的属性:", "capacity" in r1.__dict__)  # True
    print("类上的没动:", "capacity" in InterviewRoom.__dict__)  # True（值是 6）


if __name__ == "__main__":
    main()
