"""
squares = [x**2 for x in range(5)]
print(squares)

evens = [x for x in range(10) if x % 2 == 0]
print(evens)

labels = ["even" if x % 2 == 0 else "odd" for x in range(3)]
print(labels)


# 二维列表展开
matrix = [[1, 2], [3, 4]]
# for 语句子句是从左到右书写，相当 于嵌套的普通for循环
flat = [n for row in matrix for n in row]
print(flat)

flat = []
for row in matrix:
    for n in row:
        flat.append(n)
print(flat)


# 字典推导式
squares = {x: x**2 for x in range(5)}
print(squares, type(squares))

scores = {"Alice": 85, "Bob": 58, "charlie": 71}
passed = {name: score for name, score in scores.items() if score >= 60}
print(passed)

result = {name: score + 10 for name, score in scores.items()}
print(result)


# 集合推导式
tags = ["py", "web", "py", "api"]
unique = {tag for tag in tags if len(tag) >= 3}
print(unique)
unique2 = set(tags)
print(unique2)
"""

# 生成器表达式


def double(x):
    print(f"Doubling {x}...")
    return x * 2


evens = (double(x) for x in range(10) if x % 2 == 0)
# <generator object <genexpr> at 0x0000022DBACB8380>
print(evens)
print(list(evens))
