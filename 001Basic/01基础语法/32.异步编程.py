import asyncio

"""

import os
import threading
import time

print(f"主进程PID:{os.getpid()}")
print(f"主线程ID:{threading.current_thread().name}")


def worker():
    print(f"子线程ID:{threading.current_thread().name}")


t = threading.Thread(target=worker, name="WorkerThread")
t.start()
t.join()



# 定义一个异步函数 协程函数
async def fetch_data(name: str, delay: float):
    print(f"{name} 开始", flush=True)
    # 异步休眠delay秒 在休眠期间，会让当前函数挂起等待，让出控制权
    await asyncio.sleep(delay)
    print(f"{name} 完成", flush=True)
    return name


# Result of async function call is not used;
# use "await" or assign result to variable


async def main():
    tasks = [fetch_data("A", 3), fetch_data("B", 3), fetch_data("C", 3)]
    results = await asyncio.gather(*tasks)
    print(results)


# asyncio.run(main()) 会自动创建并启动事件循环，运行 main 协程，结束后关闭循环。
asyncio.run(main())

# python主进程也是单线程的吗？
# 是的,Python主进程默认是单线程
# 更准备的说是python解释器在启动时，主进程会运行一个主线程，你的代码就会运行在这个主线程中
# python中也可以创建多线路程 threading.Thread

# 协程和线程的关系是什么
# 协程是用户态调度的轻量级并发单元，线程是操作系统调度的执行单元


#           线程      VS   协程
# 调度者   操作系统        用户程序(事件循环)
# 切换开销  较高           极低 （函数级别的切换）



# 协程和异步函数是同一个东西的两种视角

import asyncio


# 定义一个协程函数 也叫异步函数
async def my_coroutine():
    print("middle")
    await asyncio.sleep(1)
    return "Done"


# 调用协程函数并不会立刻执行代码，而是会返回一个协程对象
coro_obj = my_coroutine()
print("coro_obj", type(coro_obj))  # coro_obj <class 'coroutine'>
# result = await coro_obj
print("before")
asyncio.run(coro_obj)
print("after")

# 协程函数 用async def 定义的函数 async def fetch()
# 协程对象 调用协程函数返回的对象 coro = fetch()
# 异步函数 协程函数的另一种叫法 async def fetch()


# 不同的语言实现协程的方式不一样
# python里的 协程是通过事件循环(用户态)
# Go里协程是通过运行时调度器实现
# js是的协程其实是用生成器实现的吗？
# 在以前，老版本中，在async /await实现之前，开发者可以通过生成器+Promise模拟协程
# 在现在的新版本的js中，因为有了async/await ，这是js在语层面上实现的原生协程



import asyncio


async def fetch_data(name: str, delay: float):
    print(f"{name}开始", flush=True)
    await asyncio.sleep(delay)
    print(f"{name}完成")
    return name


async def main():
    results = await asyncio.gather(
        fetch_data("A", 1), fetch_data("B", 2), fetch_data("C", 3)
    )
    print(results)


print(f"开始", flush=True)
print(f"结束", flush=True)
asyncio.run(main())


import asyncio


async def fetch_data(name: str, delay: float):
    print(f"{name}开始", flush=True)
    await asyncio.sleep(delay)
    print(f"{name}完成")
    return name


async def main():
    task = asyncio.create_task(fetch_data("A", 1))
    print("task", type(task))
    result = await task
    print(result)


asyncio.run(main())



import asyncio


async def task1(name: str, delay: float):
    return "task1_result"


async def task2(task1_result: str, delay: float):
    return "task2_result"


async def task3(task2_result: str, delay: float):
    return "task3_result"


async def main():
    task1_result = await task1("名称", 1000)
    task2_result = await task2(task1_result, 1000)
    task3_result = await task3(task2_result, 1000)

    print(task3_result)


asyncio.run(main())


import asyncio
import httpx  # axios


async def fetch_status(client: httpx.AsyncClient, url: str) -> int:
    resp = await client.get(url, timeout=10.0)
    return resp.status_code


async def main():
    urls = ["https://httpbin.org/delay/1", "https://httpbin.org/delay/2"]
    async with httpx.AsyncClient() as client:
        codes = await asyncio.gather(*[fetch_status(client, url) for url in urls])
        print(codes)


asyncio.run(main())

import asyncio
import httpx


# 定义一个带超时和异常处理功能的异步请求函数
async def safe_fetch(client: httpx.AsyncClient, url: str):
    try:
        # 使用client发送GET请求URL地址，请求的超时时间为5秒
        r = await client.get(url, timeout=5.0)
        # 检查响应的结果的状态码是否正常，如果不是2XX就抛出异步
        r.raise_for_status()
        # 返回响应体的内容文本
        return r.text
    except httpx.HTTPError as e:
        return f"失败:{str(e)}"


async def main():
    urls = [
        "https://www.example.com",
        "https://www.noexistwebsite1234567890.com",
        "https://httpbin.org/delay/2",
    ]
    async with httpx.AsyncClient() as client:
        tasks = [safe_fetch(client, url) for url in urls]
        # 异步并发执行所有的任务，失败的任务返回异常对象，而不要影响其它的任务
        results = await asyncio.gather(*tasks, return_exceptions=True)
        print(results)


asyncio.run(main())



# create_task创建后，如何取消
import asyncio


async def my_task():
    try:
        print("开始任务", flush=True)
        for i in range(5):
            print(f" 工作中...{i}")
            await asyncio.sleep(1)
        print("任务正常完成")
    except asyncio.CancelledError:
        print("任务被取消")
        raise  # 重新抛出异常以便向上传播取消的状态


async def main():
    task = asyncio.create_task(my_task())
    await asyncio.sleep(2)
    task.cancel()
    print("已经请求取消", flush=True)
    try:
        await task
    except asyncio.CancelledError:
        print("任务确实已经取消了")


asyncio.run(main())
# 没看出来create_task有啥作用啊，和直接await有区别吗
# create_task创建的任务是可以取消的，但是直接 await是取消不了的


# async with是什么意思
# 是Python中异步 上下文管理器语法，它和普通的with区别在于
# 普通的with   __enter__ __exit__
# async with  await __aenter__  await__aexit__


class AsyncResource:
    async def __aenter__(self):
        print("__aenter__")
        return "resource"

    async def __aexit__(self, exc_type, exc, tb):
        print("__aexit__")


async def main():
    async with AsyncResource() as resource:
        print(resource)


asyncio.run(main())
"""
# create_task创建任务后，任务会立即执行，await只是用来拿任务的结果是吗？
# 是的 create_task创建任务后，任务会立刻开始执行
# await 只是用来等待任务完成，获取任务的返回值，捕获任务中的异常
import asyncio


async def my_task():
    try:
        print("开始任务", flush=True)
        for i in range(5):
            print(f" 工作中...{i}")
            await asyncio.sleep(1)
        print("任务正常完成")
    except asyncio.CancelledError:
        print("任务被取消")
        raise  # 重新抛出异常以便向上传播取消的状态


async def main():
    task = asyncio.create_task(my_task())
    print(
        "当create_task之后，协程里的代码会立刻开始执行，而且不会阻塞当前的代码向下执行"
    )
    await asyncio.sleep(2)
    task.cancel()
    print("已经请求取消", flush=True)
    try:
        await task
    except asyncio.CancelledError:
        print("任务确实已经取消了")


asyncio.run(main())
