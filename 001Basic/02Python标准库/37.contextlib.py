"""
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)





from contextlib import contextmanager


@contextmanager
def my_context():
    print("进入with做准备工作")
    try:
        yield "你好"
    finally:
        print("退出with做清理工作")


with my_context() as msg:
    print("在with块内", msg)

import time


@contextmanager
def timer(label: str = ""):
    # 记录进入with时的时间戳
    start = time.perf_counter()
    try:
        # 将控制权交给with块内的代码
        yield
    finally:
        elapsed = time.perf_counter() - start
        prefix = f"{label}" if label else ""
        print(f"{prefix} 耗时：{elapsed:.3f}秒")


with timer("数据处理"):
    time.sleep(1)
    print(f"执行业务逻辑")


from contextlib import closing


class SimpleResource:
    def __init__(self) -> None:
        print(f"资源已经打开")

    def close(self):
        print(f"资源已经关闭")


simple_resource = SimpleResource()

with closing(simple_resource):
    print("正在使用资源")

from contextlib import suppress
import os

with suppress(FileNotFoundError):
    os.remove("可能不在存在的文件.txt")
print("程序继续执行")



class _GeneratorContextManager:
    def __init__(self, func, args, kwargs):
        self.gen = func(*args, **kwargs)

    def __enter__(self):
        try:
            # 启动生成器到yield,返回yield 后面的值
            return next(self.gen)
        except StopIteration:
            raise RuntimeError("生成器未yield")

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            try:
                # 正常退出，执行yield 后面的代码
                next(self.gen)
            except StopIteration:
                return False
            else:
                raise RuntimeError("生成器多yield了一次")
        else:
            try:
                # 抛异常进生成器
                self.gen.throw(exc_type, exc_val, exc_tb)
            except StopIteration:
                return False
            except Exception as e:
                raise e
            else:
                raise RuntimeError("生成器yield了但未处理异常")


def contextmanager(func):
    def helper(*args, **kwargs):
        return _GeneratorContextManager(func, args, kwargs)

    return helper


@contextmanager
def my_context():
    print("进入with做准备工作")
    try:
        yield "你好"
    finally:
        print("退出with做清理工作")


with my_context() as msg:
    print("在with块内", msg)


from contextlib import asynccontextmanager


class Resource:
    def __init__(self) -> None:
        pass

    async def do_work(self):
        print("do_work")


async def acquire():
    return Resource()


async def release(resource):
    print("释放资源" + resource)


@asynccontextmanager
async def async_resource():
    print("获取资源")
    resource = await acquire()
    try:
        yield resource
    finally:
        print("释放资源")
        await release(resource)


async def main():
    async with async_resource() as resource:
        await resource.do_work()


#    同步          异步
# __enter__       __aenter__
# __exit__        __aexit__

#   with          async with
# contextmanager  asynccontextmanager



def my_context1():
    print("进入with做准备工作")
    yield "你好"
    print("退出with做清理工作")


# 执行my_context()生成器函数，得到生成器对象
context = my_context1()
print(next(context))
next(context)



def my_context2():
    print("进入with做准备工作")
    try:
        yield "你好"
    finally:
        print("退出with做清理工作")


# 执行my_context()生成器函数，得到生成器对象
context = my_context2()
print(next(context))
# next(context)


# 在执行生成器函数的时候，只是返回了一个生成器，而生成器是惰性求值，而不是一个静态容器（比如说 list，set）,需要调用 next 或者for 循环求值。可不可以这样理解
# 完全 正确
# 调用生成器函数返回生成器对象（此时并没有执行任何代码）
# 生成器是惰性的，只会在 next()/send()/throw()/for时才执行到下一个yield
# 不是容器，不存储值，按需生产，用完就弃


def gen():
    print("开始执行1")
    yield 1
    print("开始执行2")
    yield 2
    print("开始执行3")
    yield 3


g = gen()

for item in g:
    print(item)

# 生成器 就是一种迭代器
# 你可以认为迭代器是一个接口，生成器是它的一种实现
"""

# 生成器本身就是迭代器
from collections.abc import Iterable, Iterator, Generator


def gen_func():
    yield 1


g = gen_func()
print(isinstance(g, Iterable))  # True
print(isinstance(g, Iterator))  # True
print(isinstance(g, Generator))  # True
# 生成器是 生成器，也是迭代器，更是可迭代对象
# 因为g是通过调用生成器函数得到的，所以它是生成器
# 它实现了 __iter__()方法，所以它是可迭代对象
# 它实现了 __next__()方法，所以它是迭代器
