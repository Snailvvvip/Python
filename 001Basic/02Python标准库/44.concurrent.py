"""
from concurrent.futures import ThreadPoolExecutor
import time


def fetch(url):
    time.sleep(1)
    return f"{url}完成"


# 待请求的url列表
urls = ["http://a.com", "http://b.com", "http://c.com"]
# 创建最多3个并发线程的线程池
with ThreadPoolExecutor(max_workers=3) as executor:
    # map批量提交任务，按顺序返回结果
    for result in executor.map(fetch, urls):
        print(result)

# 创建最多3个并发线程的线程池
with ThreadPoolExecutor(max_workers=3) as executor:
    # 为每个URL提交任务，得到Future列表
    futures = [executor.submit(fetch, url) for url in urls]
    # 遍历Future,阻塞等待并获取结果
    for future in futures:
        print(future.result())


from concurrent.futures import ProcessPoolExecutor
import math


# 判断一个数是不是质数
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


numbers = [11112222333, 4445555322555, 555556645555]
# 默认 max_workers 等于 CPU 核心数，适合充分利用多核做计算。
# 在windows里进程池必须放在main块内部
# 因为windows上创建子进程的时候会重新导入主模块，没有保护的话会导致 无限递归创建进程
if __name__ == "__main__":
    # 创建进程池并批量计算
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(is_prime, numbers))
    print(list(zip(numbers, results)))

# executor.map(fetch, urls)中的map是怎么执行的？
# Promise.all([p1,p2,p3]) [p1result,p2result,p3result]


import time
import queue
import threading


class Future:
    代表异步执行的结果，类似于node.js中的 promise

    def __init__(self) -> None:
        self._result = None  # 成功后的结果值
        self._exception = None  # 失败后的错误原因，或者说错误对象
        self._event = threading.Event()
        self._lock = threading.Lock()

    def set_result(self, result):
        # 加锁防止并发冲突
        with self._lock:
            # 把成功执行后的结果放在_result属性上
            self._result = result
            self._event.set()

    def set_exception(self, exc):
        # 加锁防止并发冲突
        with self._lock:
            # 把成功执行后的结果放在_result属性上
            self._exception = exc
            self._event.set()

    def result(self,timeout:float=None):
        if not self._event.wait(timeout):
            raise TimeoutError("操作超时”)
        if self._exception:
            raise self._exception
        return self._result


class ThreadPoolExecutor:
    def __init__(self, max_workers: int = 3) -> None:
        self.max_workers = max_workers
        self._task_queue = queue.Queue()  # 任务队列
        self._workders = []  # 线程列表
        self._shutdown = False  # 是否已经关闭
        self._lock = threading.Lock()

    def __enter__(self):
        self._start_workers()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.shutdown()

    def _start_workers(self):
        for _ in range(self.max_workers):
            t = threading.Thread(target=self._worker_loop)
            t.daemon = True
            t.start()
            self._workders.append(t)

    def _worker_loop(self):
        工作线程的循环
        while not self._shutdown:
            try:
                fn, args, future = self._task_queue.get(timeout=1)
                try:
                    # 执行任务
                    result = fn(*args)
                    # 把任务执行的结果放到或者设置到future
                    future.set_result(result)
                except Exception as e:
                    future.set_exception(e)
            except queue.Empty:
                continue

    def submit(self, fn, *args, **kwargs):
        提交单个任务，返回Future对象
        if self._shutdown:
            raise RuntimeError("线程池已经关闭")
        future = Future()
        self._task_queue.put((fn, args, future))
        return future

    def map(self, fn, iterable):
        futures = [self.submit(fn, item) for item in iterable]
        for future in futures:
            yield future.result()

    def shutdown(self, wait: bool = True):
        self._shutdown = True


def fetch(url):
    time.sleep(1)
    return f"{url}完成"


# 待请求的url列表
urls = ["http://a.com", "http://b.com", "http://c.com"]
with ThreadPoolExecutor(max_workers=3) as executor:
    # 为每个URL提交任务，得到Future列表
    futures = []
    for url in urls:
        future = executor.submit(fetch, url)
        futures.append(future)
    # 遍历Future,阻塞等待并获取结果
    for future in futures:
        print(future.result())


# 创建最多3个并发线程的线程池
# with ThreadPoolExecutor(max_workers=3) as executor:
#    # map批量提交任务，按顺序返回结果
#    for result in executor.map(fetch, urls):
#        print(result)


import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def worker(delay):
    time.sleep(delay)
    return delay


tasks = [5, 1, 3, 2]
with ThreadPoolExecutor(max_workers=1) as executor:
    # 提交所有的任务，用字典关联Future与原始参数
    futures = {executor.submit(worker, delay): (delay,) for delay in tasks}
    # 按完成的顺序处理
    for future in as_completed(futures):
        print(f"{time.strftime('%S')}秒得到结果:{future.result()}")

# 如果线程池没有执行完，as_completed是不是会一直阻塞着，直到执行完了，才会进入for in循环是吗?
# 不是的as_completed是边完成边yield ,不会等所有的任务都完成后再进入循环


# 导入线程池和 as_completed
from concurrent.futures import ThreadPoolExecutor, as_completed

# 导入 time 计时
import time

# 导入 random 模拟随机耗时
import random


# 模拟下载函数
def download(url, file_id):
    # 随机等待 0.5~1.5 秒
    time.sleep(random.uniform(0.5, 1.5))
    # 返回文件信息字典
    return {"file_id": file_id, "url": url, "size": random.randint(100, 1000)}


# 5 个待下载文件 (url, id)
files = [(f"http://example.com/f{i}.zip", i) for i in range(1, 6)]
# 记录开始时间
start = time.time()

# 最多 3 个并发下载
with ThreadPoolExecutor(max_workers=3) as executor:
    # 提交所有下载任务
    futures = {executor.submit(download, url, fid): fid for url, fid in files}
    # 按完成顺序处理结果
    for future in as_completed(futures):
        fid = futures[future]
        try:
            r = future.result()
            print(f"文件 {r['file_id']} 完成，{r['size']} KB")
        except Exception as e:
            print(f"文件 {fid} 失败: {e}")

# 打印总耗时
print(f"总耗时: {time.time() - start:.2f} 秒")


# 导入 os 获取 CPU 核心数
import os

# 获取 CPU 核心数，获取失败时默认 4
cpu_count = os.cpu_count() or 4
# I/O 密集型建议的 worker 数
io_workers = min(32, cpu_count * 4)
# CPU 密集型建议的 worker 数
cpu_workers = cpu_count


import time
import queue
import threading


class Future:
    def __init__(self) -> None:
        self._result = None  # 成功后的结果值
        self._exception = None  # 失败后的错误原因，或者说错误对象
        self._event = threading.Event()
        self._lock = threading.Lock()

    def set_result(self, result):
        # 加锁防止并发冲突
        with self._lock:
            # 把成功执行后的结果放在_result属性上
            self._result = result
            self._event.set()

    def set_exception(self, exc):
        # 加锁防止并发冲突
        with self._lock:
            # 把成功执行后的结果放在_result属性上
            self._exception = exc
            self._event.set()

    def result(self):
        if self._exception:
            raise self._exception
        return self._result


# 导入线程池和 as_completed
from concurrent.futures import ThreadPoolExecutor

# 导入 time 计时
import time

# 导入 random 模拟随机耗时
import random
import queue
import threading


class Future:
    def __init__(self) -> None:
        self._result = None  # 成功后的结果值
        self._exception = None  # 失败后的错误原因，或者说错误对象
        self._event = threading.Event()
        self._lock = threading.Lock()
        self._callbacks = []  # 存储回调函数

    def add_done_callback(self, fn):
        with self._lock:
            if self.done():
                fn(self)
            else:
                self._callbacks.append(fn)

    def done(self):
        return self._event.is_set()

    def set_result(self, result):
        # 加锁防止并发冲突
        with self._lock:
            # 把成功执行后的结果放在_result属性上
            self._result = result
            self._event.set()
            # 触发所有的回调
            self._invoke_callbacks()

    def set_exception(self, exc):
        # 加锁防止并发冲突
        with self._lock:
            # 把成功执行后的结果放在_result属性上
            self._exception = exc
            self._event.set()
            # 触发所有的回调
            self._invoke_callbacks()

    def _invoke_callbacks(self):
        for cb in self._callbacks:
            cb(self)
        self._callbacks.clear()

    def result(self):
        if self._exception:
            raise self._exception
        return self._result


def as_completed(futures):
    ""
    按完成顺序返回Future对象
    工作原理：
    1. 为每个Future注册完成的回调 类似promise.then
    2. 回调将完成的Future放入队列中
    3. 主循环从队列中取出并yield
    ""
    # 创建一个线程安全的队列
    done_queue = queue.Queue()

    # 完成回调，将Future放入队列中
    def on_complete(future):
        done_queue.put(future)

    # 为所有的future注册回调
    for future in futures:
        future.add_done_callback(on_complete)
    # 等待并yield完成的future
    remaining = set(futures)  # 未完成的任务集合
    while remaining:
        # 阻塞等待下一个完成的任务
        future = done_queue.get()
        # 如果此future已经完成了，则可以把它从集合中删除
        remaining.remove(future)
        # 产出此future
        yield future


# 模拟下载函数
def download(url, file_id):
    # 随机等待 file_id 秒
    time.sleep(file_id)
    # 返回文件信息字典
    return {"file_id": file_id, "url": url, "size": file_id * 1000}


# 5 个待下载文件 (url, id)
files = [(f"http://example.com/f{i}.zip", i) for i in range(1, 6)]
# 记录开始时间
start = time.time()

# 最多 3 个并发下载
with ThreadPoolExecutor(max_workers=3) as executor:
    # 提交所有下载任务
    futures = {executor.submit(download, url, fid): fid for url, fid in files}
    # 按完成顺序处理结果
    for future in as_completed(futures):
        fid = futures[future]
        try:
            r = future.result()
            print(f"文件 {r['file_id']} 完成，{r['size']} KB")
        except Exception as e:
            print(f"文件 {fid} 失败: {e}")

# 打印总耗时
print(f"总耗时: {time.time() - start:.2f} 秒")
"""

# threading.Event是线程间通信的简单的信号机制

import threading
import time

# 创建事件
event = threading.Event()


def waiter():
    print("等待中...")
    # 阻塞直到被设置
    event.wait()
    print("收到信号，继续执行")


def setter():
    time.sleep(2)
    print("发送信号")
    event.set()  # 唤醒所有的等待的线程


threading.Thread(target=waiter).start()
threading.Thread(target=setter).start()


# 创建互斥锁
lock = threading.Lock()
print(lock, type(lock))

# # 只要用到了这个event的线程，收到消息都可以通过，不是类似于mq那种只能消费一次是吧
