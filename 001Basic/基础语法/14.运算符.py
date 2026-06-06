"""
a, b = 10, 3
print(a + b, a - b, a / b, a // b, a % b, a > b, a == b)
"""

user_input = None
name = user_input or "匿名"
print(name)

config = {"port1": 8080}
port = config.get("port") or 8080
print(port)


count = 0
count += 1
count *= 1.08
print(count)


result = 2 + 3 * 4
result = (2 + 3) * 4
