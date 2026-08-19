"""运算符 · 位运算

& | ^ >> << ~
"""

if __name__ == "__main__":
    a, b = 12, 10  # 0b1100, 0b1010

    # 二进制用 0b 开头：12 = 8+4 = 0b1100，10 = 8+2 = 0b1010
    #   1100
    # & 1010
    # ------
    #   1000  每一位都 1 才为 1，只有值 8 那位 → 8
    print(f"{a} &  {b} = {a & b}")  # 8  两位都为 1 才为 1
    print(f"{a} |  {b} = {a | b}")  # 14  至少一位为 1
    print(f"{a} ^  {b} = {a ^ b}")  # 6   两位不同才为 1
    print(f"{a} << 1 = {a << 1}")  # 24  左移补 0（等价 *2）
    print(f"{a} >> 1 = {a >> 1}")  # 6   右移（等价 //2）
    print(f"~{a} = {~a}")  # -13 按位取反，等于 -(a+1)

    # 实际用途：用位标志（bit flags）表示权限组合
    # 每个权限占一个二进制位：1=001、2=010、4=100；| 把某位变 1（加权限），& ~ 把某位变 0（去权限）
    READ, WRITE, EXEC = 1, 2, 4
    perms = READ | EXEC
    # bool(...) 把结果变成 True/False：非零是 True，零是 False
    print(f"权限 {perms} 含 READ: {bool(perms & READ)}, 含 WRITE: {bool(perms & WRITE)}")
    perms &= ~WRITE  # &= 即 perms = perms & ~WRITE
