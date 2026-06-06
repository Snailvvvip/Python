"""
users = ["alice", "bob"]
print(users)
mixed = [1, "ok", True]
print(mixed)
empty = []
print(empty)


fruits = ["apple", "banana", "orange"]
print(fruits[0])
print(fruits[-1])
print(fruits[1:3])
fruits[1] = "blueberry"
print(fruits)


# 列表就类似于js的数组
items = [1, 2, "a"]
items.append(3)  # items.push(3)
print(items)
items.extend([4, 5])  # 会把[4,5,6]里的每个元素依次按顺序添加到items列表的后面
print(items)
items.append([6, 7])
print(items)
items.remove(2)
print(items)
last = items.pop()
print(last)
print(items)
last = items.pop(2)
print(last)
print(items)
items.insert(2, 3)
print(items)
items.clear()
print(items)


items = [1, 2, 3, 4, 5]
items[2:4] = [0]
print(items)
# 就是没有.length    获取长度只能使用 len(arr)

# print(items.length)
print(len(items))


tags = ["python", "web"]
print(len(tags))
print("web" in tags)
print(",".join(tags))

numbers = [3, 1, 4, 1, 5]
# 原地排序会直接修改原列表
# numbers.sort()
# print(numbers)
#  返回最列表,不改变原列表
sorted_numbers = sorted(numbers)
print(numbers)
print(sorted_numbers)


orders = ["A001", "A002", "A003"]
for order_id in orders:
    print(order_id)

for index, order_id in enumerate(orders, 10):
    print(index, order_id)

sorted_numbers = sorted(numbers, reverse=True)


# 列表推导式 用一行从已有序列中生成新列表,项目中非常常用  nums.map(x=>x*x)
nums = [1, 2, 3, 4, 5]
squares = [x**2 for x in nums]
print(squares)
print(sum(x**2 for x in nums))

evens = [x for x in nums if x % 2 == 0]  # nums.filter(x=>x%2==0).map(x=>x)
print(evens)


names = ["Alice", "Bob"]
lower_names = [name.lower() for name in names]
print(lower_names)
"""

# 复制与嵌套
a = [1, 2, 3]
b = a.copy()
c = list(a)
b.append(4)
print(a)
print(b)
print(c)
