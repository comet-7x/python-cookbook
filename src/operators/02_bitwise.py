"""运算符 · 位运算

& | ^ >> << ~
"""

if __name__ == "__main__":
    a, b = 12, 10  # 0b1100, 0b1010

    print(f"{a} &  {b} = {a & b}")  # 10  两位都为 1 才为 1
    print(f"{a} |  {b} = {a | b}")  # 14  至少一位为 1
    print(f"{a} ^  {b} = {a ^ b}")  # 6   两位不同才为 1
    print(f"{a} << 1 = {a << 1}")  # 24  左移补 0（等价 *2）
    print(f"{a} >> 1 = {a >> 1}")  # 6   右移（等价 //2）
    print(f"~{a} = {~a}")  # -13 按位取反，等于 -(a+1)

    # 实际用途：用位标志（bit flags）表示权限组合
    READ, WRITE, EXEC = 1, 2, 4
    perms = READ | EXEC
    print(f"权限 {perms} 含 READ: {bool(perms & READ)}, 含 WRITE: {bool(perms & WRITE)}")
    perms &= ~WRITE  # 等价 perms = perms & (~WRITE)
