"""
a = 10
a = "hello"


# 元组的解包
name, age = "Bob", 25
# 交换变量
x, y = 10, 20
print(x, y)
y, x = x, y
print(x, y)


# 可变对象(列表=JS中的数组,字典=JS中的对象)用a=b=[]会共享一个对象,修改一个会影响另外一个
a = b = []
a.append(1)
print(b)

a, b = [], []


a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)  # 值相同
print(a is b)  # 不是一个对象,是两个不同的对象
print(a is c)  # 同一个对象

value = None
if value is None:  # 判断值是不是None使用is
    print("value 是None")
"""

# 字符串是不可变的,赋值会产生新的对象
s = "hi"
s += "!"
print(s)

# 可变 原地修改 修改的是源对象
lst = [1, 2, 3]
lst.append(4)
print(lst)

lst2 = lst
lst2.append(5)
print(lst)  # lst 和lst2共享引用,一并发生变化
