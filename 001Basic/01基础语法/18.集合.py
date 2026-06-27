"""
tags = {"python", "web", "api"}
print({1, 2, 2, 2, 3, 3})
#  元素必须为不可变类型(数字、字符串、元组)  列表 字典不能放到集合中

empty = set()
# {}不是一个集合，而是一个空字典
empty = {}


ids = [1, 1, 2, 2, 3, 3]
unique_ids = list(set(ids))
print(unique_ids)


s = {"a", "b"}
s.add("c")
print("a" in s)
s.discard("a")
print("a" in s)
print(len(s))
s.remove("c")
print(s)
"""

viewed = {"home", "cart", "pay"}
purchased = {"cart", "pay"}
# 两个集合中所有的元素
print(viewed | purchased)
print(viewed.union(purchased))

# 两个集合中共有的元素
print(viewed & purchased)
print(viewed.intersection(purchased))

# 在viewsed里有，但不在purchased里面的
print(viewed - purchased)
print(viewed.difference(purchased))

# 对称差，只在一个集合中有的元素
print(viewed ^ purchased)


for tag in viewed:
    print(tag)
