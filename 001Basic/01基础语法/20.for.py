"""
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

person = {"name": "Alice", "age": 25}
person.items()
person.keys()
person.values()


for i in range(5):
    print(i)
for i in range(2, 6):
    print(i)
for i in range(0, 10, 2):
    print(i)


fruits = ["apple", "banana", "cherry"]


def my_enumerate(iterable, start=0):
    result = []
    index = start
    for item in iterable:
        result.append((index, item))
        index += 1
    return result


for index, fruit in my_enumerate(fruits, start=10):
    print(index, fruit)


for num in [2, 5, 8, 12, 7]:
    if num > 10:
        print(f"找到: {num}")
        break
    print(f"检查: {num}")

for i in range(10):
    if i % 2 == 0:
        continue
    print(i)


# 姓名的列表
names = ["Alice", "Bob", "Charlie"]
# 分数的列表
scores = [85, 92, 78]


def my_zip(iterable1, iterable2):
    result = []
    result.append((iterable1[0], iterable2[0]))
    result.append((iterable1[1], iterable2[1]))
    result.append((iterable1[2], iterable2[2]))
    return result


# 并行遍历两个列表，按位置配对
for name, score in my_zip(names, scores):
    print(f"{name}的分数是{score}")


numbers = [2, 4, 6, 8, 10]
# 生成0-4的平方的列表
squares = [x**2 for x in range(5)]
print(squares)
positive = [x for x in numbers if x > 5]
print(positive)

new_lst = []
for x in numbers:
    if x > 5:
        new_lst.append(x)
print(new_lst)
"""

# 不要在遍历时直接修改正在遍历的列表 这样会跳过元素
numbers = [2, 4, 6, 8]
for num in numbers:
    if num % 2 == 0:
        numbers.remove(num)
print(numbers)

# 正确的做法是使用列表推导式
new_numbers = [num for num in numbers if num % 2 != 0]
print(new_numbers)
