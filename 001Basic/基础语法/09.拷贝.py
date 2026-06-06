import copy

"""
list1 = [1, 2, [3, 4]]
shallow_copy = copy.copy(list1)
print(f"原始的list1:{list1}")
print(f"shallow_copy:{shallow_copy}")
list1[2][0] = 99
print(f"原始的list1:{list1}")
print(f"shallow_copy:{shallow_copy}")

list1 = [1, 2, [3, 4]]
deep_copy = copy.deepcopy(list1)
print(f"原始的list1:{list1}")
print(f"deep_copy:{deep_copy}")
list1[2][0] = 99
print(f"原始的list1:{list1}")
print(f"deep_copy:{deep_copy}")



# 传递可变对象 函数收到的是对象引用；在函数内修改列表/字典会影响外部，重新赋值则不会：
def add_item(items):
    items.append(99)


def reset(items):
    items.clear()


my_list = [1, 2, 3]
print("原列表: ", my_list)
add_item(my_list)
print("添加99之后: ", my_list)
reset(my_list)
print("重置后", my_list)

# 可变默认参数（高频 bug）


# 这个写法是错误的,多次调用会累计
def add(x, lst=[]):
    lst.append(x)
    return lst


print(add(1))
print(add(2))


def add_fixed(x, lst=None):
    if lst is None:
        lst = []
    lst.append(x)
    return lst


print(add_fixed(1))
print(add_fixed(2))

"""
a = 100
b = 100
print(a is b)
c = "10000000000000000000000000000000000000000" * 1000
d = "10000000000000000000000000000000000000000" * 1000
print(c is d)
