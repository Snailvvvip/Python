"""
# 是一个可迭代对象
nums = [1, 2, 3]
# 就可以获取此可迭代对象的迭代器
it = iter(nums)
# 获取下一个值
first = next(it)
print(first)
second = next(it)
print(second)
third = next(it)
print(third)
fourth = next(it)  # StopIteration
print(fourth)
# 列表 字典 集合都是可迭代对象，本身不是迭代器
# 迭代用完即尽，要再遍历需要重新生成迭代器


data = ["A", "B", "C"]
it = iter(data)
print(next(it))
print(next(it))
print(next(it))
# 迭代器结束后返回默认值，不抛异常
print(next(it, "没有了"))


# 打开文件，文件对象就是一个可迭代对象，可迭代对象就是使用for循环来迭代里的每一项数据
with open("access.log", "r", encoding="utf-8") as file:
    for line in file:
        print(line)


it = iter([1, 2, 3])
# 把迭代器传给list ,就会立刻获取 迭代器里所有的元素
print(list(it))
# 迭代器只能用一次，用完就没了
print(list(it))

# 生成器是一种特殊的迭代器，用 yield 或生成器表达式创建，按需产出下一个值，不一次性算完，适合大文件、大批量数据和管道式处理。
# 生成器函数 调用含 yield 的函数时不会立刻执行函数体，而是返回生成器对象；for 或 next() 驱动执行，遇到 yield 暂停并返回值，下次从暂停处继续。


# 这是一个普通 函数，但是因为里面出现yield关键字，它立刻就成为了一个生成器函数
def lines():
    print(1)
    yield 1
    print(2)
    yield 2
    print(3)
    yield 3


print("lines", type(lines))  # function 生成器函数

it = lines()  # generator
print("it", type(it))  # generator 生成器
one = next(it)
print("one", one)
two = next(it)
print("two", two)
three = next(it)
print("three", three)
four = next(it, "没有了")
print("four", four)



# 生成器表达式
# squares_list = [x**2 for x in range(10000000)]
# print(squares_list)

squares_gen = (x**2 for x in range(10))
print(squares_gen)
next(squares_gen)
for item in squares_gen:
    print(item)


# 把迭代委托给子生成器或可迭代对象，少写一层 for：
def chain(*sources):
    for src in sources:
        yield from src
        # for item in src:
        #    yield item


lst1 = [1, 2, 3]
lst2 = [4, 5, 6]
for item in chain(lst1, lst2):
    print(item)


# for 循环在做什么？
#  items是一个可迭代对象，可迭代对象需要实现 __iter__方法
items = [1, 2, 3]
# for item in items:
#    print(item)
# 把items这个可迭代对象传给iter内置函数，就得到了这个items可迭代对象的迭代器
# 迭代器需要实现  __iter__方法和 __next__方法
# 只要一个对象实现了__iter__方法和 __next__方法，那么它就是一个迭代器，这二个方法构成了一个可迭代协议
iterator = iter(items)
# iterator = items.__iter__()
# 手工模拟for循环
while True:
    try:
        # 调用__next__()方法获取下一个元素
        x = next(iterator)
        # x = iterator.__next__()
    except StopIteration:
        break
    print(x)


# 在python里前后带二个下划线的属于魔术方法，也就是在类的内部约定的好方法名，它们会在特殊的时刻被调用
from typing import Any


class Pipe:
    def __init__(self, func):
        self.func = func

    # 运算符重载
    def __ror__(self, source):
        return self.func(source)

    # TypeError: 'Pipe' object is not callable
    def __call__(self, *args, **kwargs):
        return self.func(*args, **kwargs)


@Pipe
def map(iterable):
    return (x * 2 for x in iterable)


@Pipe
def filter(iterable, predicate=None):
    if predicate is None:
        return iterable
    return (x for x in iterable if predicate(x))


@Pipe
def take(iterable, n):
    from itertools import islice

    return islice(iterable, n)


# result = range(100) | map(lambda x: x * 2) | filter(lambda x: x > 50) | take(10)
result = range(100) | map | filter | take
print(list(result))



class Pipe:
    def __init__(self, func):
        self.func = func

    # 运算符重载
    def __ror__(self, source):
        return self.func(source)


def double(iterable):
    return (item * 2 for item in iterable)


map = Pipe(double)



def predicate(iterable):
    return (item for item in iterable if item > 5)


filter = Pipe(predicate)


def islice(iterable):
    from itertools import islice

    return islice(iterable, 5)


take = Pipe(islice)

result = range(10) | map | filter | take
print(list(result))


from typing import Any


class Pipe:
    def __init__(self):
        pass

    # 一旦你在类里面编写一这样的一个约好的魔术方法，那么此类的实例就可以当成函数来调用了
    def __call__(self, *args: Any, **kwds: Any) -> Any:
        print("Pipe call")


pipe = Pipe()
# TypeError: 'Pipe' object is not callable
# 类的实例默认情况下是不能当函数来调用的
print(pipe())


# 可迭代对象 vs 迭代器
from collections.abc import Iterable, Iterator

lst = [1, 2, 3]
it = iter(lst)
# 可迭代对象不一定是迭代器 迭代器一定是可迭代对象
print(isinstance(lst, Iterable))  # True
print(isinstance(lst, Iterator))  # Flase
print(isinstance(it, Iterator))  # True

# 含 yield 的函数、生成器表达式 (x for x in data) 会由 Python 自动实现 __iter__ / __next__，无需手写协议方法。


# 生成器函数
def gen():
    yield 1
    yield 2
    yield 3


# 执行生成器函数就会得到生成器
it = gen()
print(next(it))
print(next(it))




# 实现自定义可迭代对象
# 可迭代对象就是数据源
class MyIterable:
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index < len(self.data):
            val = self.data[self.index]
            self.index += 1
            return val
        else:
            raise StopIteration


my_iterable = MyIterable(["A", "B", "C"])
# "MyIterable" is not iterable  "__iter__" method not defined
# "MyIterable" is not iterable  "__next__" method not defined on type "MyIterable"
# for item in my_iterable:
#    print(item)
# 把可迭代对象传递给next,得到迭代器
it = iter(my_iterable)
v1 = next(it)
print(v1)
v2 = next(it)
print(v2)
v3 = next(it)
print(v3)



# 迭代器，负责遍历
class MyIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    # 迭代器也必须实现__iter__,也就是迭代器本身也必须是一个可迭代对象
    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            val = self.data[self.index]
            self.index += 1
            return val
        else:
            raise StopIteration


class MyIterable:
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        return MyIterator(self.data)


my_iterable = MyIterable(["A", "B", "C"])
it = iter(my_iterable)
v1 = next(it)
print(v1)
v2 = next(it)
print(v2)
v3 = next(it)
print(v3)
v4 = next(it)
print(v4)


def gen():  # Generator Function
    yield 1
    yield 2
    yield 3


it = gen()  # Generator 就是一种迭代器，因为它内部自动实现了__iter__和__next__方法
"""

# list(iter)   list传入迭代器  也是调用的next挨个取值的吗
# 是的list 还是for 最终也都是调用next


# 迭代器，负责遍历
class MyIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    # 迭代器也必须实现__iter__,也就是迭代器本身也必须是一个可迭代对象
    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            val = self.data[self.index]
            self.index += 1
            return val
        else:
            raise StopIteration


class MyIterable:
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        return MyIterator(self.data)


my_iterable = MyIterable(["A", "B", "C"])
it = iter(my_iterable)
for item in it:
    print(item)
# lst = list(my_iterable)
# print(lst)
# new_list = []
## for item in my_iterable:
##    new_list.append(item)
# it = iter(my_iterable)
# new_list.append(next(it))
# new_list.append(next(it))
# new_list.append(next(it))
# print(new_list)
