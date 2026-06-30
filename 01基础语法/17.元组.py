# 元组是有序、不可变的集合，语法用圆括号 ()。创建后不能增删改元素
"""
point = (10, 20)
config = ("localhost", 8080)

empty = ()
nums = (1, 2, 3)
one = (42,)
two = 42
print(one, type(one))
print(two, type(two))
also_one = (42,)
print(also_one, type(also_one))

# 还可以从列表转换过来
data = tuple([1, 2, 3])
print(data, type(data))


fruits = ("apple", "banana", "orange")
print(fruits[0], fruits[-1], fruits[1:3])
# fruits[0] = "blueberry"

t1 = (1, 2)
t2 = (3, 4)
print(t1 + t2)
print(2 in t1)
print(len(t1))
# 元组里只有少数几个方法
t = (1, 2, 3, 4, 5)
print(t.count(2))  # 统计这个2在元组中出现的次数
print(t.index(3))  # 获取3在元组中第一次出现的位置


# 元组好像有也能改  元素是 字典或者列表的时候 里面的字典和列表都能改  引入没有变
lst = [1, 2, 3]
t = (lst, 4, 5)
t[0].append(4)
print(t)


one = (1, 2, 3)
two = (4, 5, 6)
all = (one, two)
print(all)
one = 200, "OK"
two = (200, "OK")
print(one, type(one))
print(two, type(two))



# 元组的解包
def get_status():
    return 200, "Ok"


code, message = get_status()
print(code, message)

a, b = 10, 20
b, a = a, b

name, _, city = ("Alice", 20, "Beijing")
print(name, city)


lst = [1, 2, 3]
t = (4, 5, 6)

# person = {t: 1,lst:2}


# 元组可作 dict 的键
locations = {(31.2, 121.5): "上海"}

# 列表不能作键
# {[1, 2]: "x"}   # TypeError


def get_status():
    return 200, "Ok"


status = get_status()
code = status[0]
message = status[1]
print(code, message)

# 单元素元组别忘逗号：(item,) 不是 (item)
tuple1 = (100,)


tuple1 = (1, 2, 3)
# tuple1[0] = 100
lst = list(tuple1)
lst[0] = 100
"""

t = (1, 2, 3, "a", "b")

lst = list(t)
print(lst, type(lst))
lst.append(5)
print(lst)
lst[1] = 100
print(lst)
