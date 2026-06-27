"""
count = 42
offset = -1
total = 1_000_000
print(type(count))  # <class 'int'>


# ValueError: invalid literal for int() with base 10: 'aaa'
print(int("100"))
print(int(3.14))
print(int(True))
print(int("FF", 16))


a, b = 10, 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a**b)
print(a == b)
print(a > b)


page, page_size = 2, 10
offset = (page - 1) * page_size


print(abs(-5))
print(max(1, 5, 2))
print(min(1, 5, 2))
print(sum([1, 2, 3, 4]))


print(0.1 + 0.2)



print(Decimal("0.1") + Decimal("0.2"))



# js  import {Decimal} from decimal
from decimal import Decimal

amt = Decimal("1234.5")
print("{:.2f}".format(amt))  # 1234.50


a, b = 5, 3
print(bin(a))
print(bin(b))
# a=101
# b=011
print(a & b)  # 1
print(a | b)  # 7
print(a ^ b)  # 6
print(~a)  # -6
print(a << 1)  # 1010 8+2=10
print(a >> 1)  # 2
"""

READ = 1 << 0  #   0001
WRITE = 1 << 1  #  0010
DELETE = 1 << 2  # 0100
ADMIN = 1 << 3  #  1000

user_perm = READ | WRITE | ADMIN

if user_perm & WRITE:
    print("有WRITE写权限")

user_perm |= DELETE
if user_perm & DELETE:
    print("有DELETE删除权限")

# 撤销管理员权限 1000 0111
user_perm &= ~ADMIN
print(bin(user_perm))
if user_perm & ADMIN:
    print("有ADMIN权限")


READ = 4
WRITE = 2
EXECUTE = 1
user_perms = READ | WRITE | EXECUTE
print(user_perms)
