import threading
import time

"""

# 定义工作函数，接收线程名和延迟秒数
def worker(name, delay):
    print(f"线程{name}开始")
    time.sleep(delay)
    print("current_thread:", threading.current_thread().name)
    print(f"线程{name}结束")


# 创建线程A,目标函数是worker,worker函数的参数是A 2
t1 = threading.Thread(target=worker, args=("A", 2))
t2 = threading.Thread(target=worker, args=("B", 3))
# 启动线程A
t1.start()
t2.start()
# 等待线程A结束
t1.join()
t2.join()
print("所有的线程已经运行完毕")

# 共享计数器 ，初始值为0
counter = 0
# 创建互斥锁
lock = threading.Lock()


def increment():
    # 声明使用全局变量counter
    global counter
    for _ in range(100_000):
        # 获取锁后修改共享变量，确保原子性
        with lock:
            counter += 1


threads = [threading.Thread(target=increment) for _ in range(10)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(counter)
"""

import threading
import queue
import time

# 创建一个线程安全的队列
q = queue.Queue()


# 生产者 向队列中放入5条数据
def producer():
    for i in range(5):
        # 放入数据
        q.put(f"数据-{i}")
        # 模拟生产间隔
        time.sleep(0.3)
    # 放入None表示结束信号
    q.put(None)


# 消费者 从队列中取出并处理数据
def consumer():
    while True:
        # 阻塞并等待从队列中获取数据
        item = q.get()
        # 如果收到的是结束信号则退出循环
        if item is None:
            break
        print(f"消费 {item}")


threading.Thread(target=producer).start()
threading.Thread(target=consumer).start()
