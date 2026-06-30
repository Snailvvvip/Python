"""
pi = 3.14
price = 19.99
ratio = 7 / 3  # 2.3333333333333335

print(float("3.14"))  # 从字符串解析
print(type(pi))  # <class 'float'>


print(0.1 + 0.2)
# 不要使用==直接比较浮点数
print(0.1 + 0.2 == 0.3)
import math

# 当需要判断是否接近的时候可以使用math.isclose
print(math.isclose(0.1 + 0.2, 0.3))

price = 19.9876
print(round(price, 2))
print(f"{price:.2f}")
"""

from decimal import Decimal

a = Decimal("0.1")
b = Decimal("0.2")
print(a + b)

total = Decimal("19.99") * Decimal("3")
print(total)
