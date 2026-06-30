"""
# 导入 datetime 相关类
from datetime import datetime, timedelta, timezone

# 获取当前本地时间
now = datetime.now()
print(now)
# 字符串解析为 datetime 对象
dt = datetime.strptime("2027-05-21", "%Y-%m-%d")
print(dt)
# datetime 格式化为字符串
print(now.strftime("%Y-%m-%d %H:%M:%S"))
# 当前时间加 7 天
deadline = now + timedelta(days=7)
print(deadline)
# 获取 UTC 时间，存库常用
utc = datetime.now(timezone.utc)
# UTC协调世界时 Coordinated Universal Time
print(utc)

# UTC时间 全球统一的时间标准
utc_now = datetime.now(timezone.utc)
print(utc_now)
# 本地时间 依赖电脑时区的设置
local_now = datetime.now()  # 无时区偏移
print(local_now)  # 北京时间东八区 +8小时
# 保存数据库的话一般存的是utf的时间，不能存本地时间
# 操作时间戳

import time

# 可以获取当前的时间戳
ts = time.time()
print(ts)
print(int(time.time()))

# 指定时间的时间戳
dt = datetime(2026, 6, 6, 14, 11, 0)
ts = dt.timestamp()
print(ts)
# 时间戳一般来说都是基于UTF计算的，不依赖本地时区
# 在同一时刻，全球的时间戳是一样的


# 导入 os、sys、logging 模块
import os, sys, logging

# 读取环境变量，不存在时用空字符串
DATABASE_URL = os.getenv("DATABASE_URL", "")
print("DATABASE_URL", DATABASE_URL)
# len(sys.argv)  脚本参数；sys.exit(1) 异常退出
print(sys.argv, len(sys.argv))
# 配置日志级别
logging.basicConfig(level=logging.INFO)
# 获取当前模块的 logger
logger = logging.getLogger(__name__)
logger.debug("debug")
logger.info("ok")
# 记录错误并附带异常堆栈
logger.error("fail", exc_info=True)





class Counter:
    # python中的this就是self
    def __init__(self, iterable=None):
        self._data = {}
        if iterable:
            for item in iterable:
                # "__getitem__" method not defined on type "Counter*"
                # "__setitem__" method not defined on type "Counter*"
                # self[item] += 1
                old_value = self._data.get(item, 0)
                self._data[item] = old_value + 1
                # self.data[item] += 1

    # def __setitem__(self, key, value):
    #    self.data[key] = value

    # def __getitem__(self, key):
    #    return self.data.get(key, 0)

    def __repr__(self) -> str:
        return f"${type(self)}({self._data})"


class Counter:
    def __init__(self, iterable=None):
        self._data = {}
        if iterable:
            for item in iterable:
                self[item] += 1

    def __setitem__(self, key, value):
        self._data[key] = value

    def __getitem__(self, key):
        return self._data.get(key, 0)

    def __repr__(self) -> str:
        return f"Counter({self._data})"


# 统计每个元素出现的次数
counter = Counter(["a", "b", "c", "d", "a", "b"])
print(counter)
print(counter["a"])


from collections import defaultdict

# 访问不存在的键的时候会自动创建默认值(比如空列表)
# 按某字段分组时不南要事先判断key是否存在
groups = defaultdict(list)
users = [
    {"name": "Alice", "city": "Beijing"},
    {"name": "Bob", "city": "Shanghai"},
    {"name": "Charlie", "city": "Guangzhou"},
]
for u in users:
    groups[u["city"]].append(u)
print(groups)


import re

phone = "15718856132"
email = "zhangsan@qq.com"
text = "这是 一个  有      多个  空白  的文本"
# 正则匹配

if match_result:
    print(f"手机号匹配成功：{match_result.group()}")
# 搜索

if search_result:
    print(f"邮件@及后缀{search_result.group()}")
# 替换

print(replced_text)


import functools

age = 20


# lru Least Recently Used(最近最少使用) 核心思想是淘汰掉最长时间没有被访问的数据
def lru_cache(maxsize: int = 10):
    def decorator(func):  # func=load_config
        # 缓存字典
        cache = {}
        # LRU顺序列表，最近使用的key在末尾
        lru_keys = []

        def wrapper(*args, **kwargs):  # load_config=wrapper
            # 构造缓存的key
            key = args
            # 如果命中了缓存
            if key in cache:
                # 如果key已经存在于lru_keys列表中了
                if key in lru_keys:
                    # 把这个key从列表中删除
                    lru_keys.remove(key)
                    # 再把这个key添加列表的尾部表示最新用到这个key
                    lru_keys.append(key)
                    print(f"缓存命中 {func.__name__}{key}")
                    return cache[key]

            print(f"[缓存未命中]{func.__name__}{key}")
            # 执行计算获取返回的结果
            result = func(*args, **kwargs)
            # 把结果以key result的方式放入缓存中
            cache[key] = result
            # 把最新用到的key放到key列表的尾部
            lru_keys.append(key)
            # 如果加入新的key后列表长度超过了最大长度限制
            if len(cache) > maxsize:
                # 弹出或者说删除最久未使用的也就是列表开头的那个元素
                oldest_key = lru_keys.pop(0)
                del cache[oldest_key]
                print(f"[淘汰缓存]删除{oldest_key}")
            return result

        return wrapper

    return decorator


# 缓存函数的结果，最多缓存10个，避免重复加载配置，提升应用性能
@lru_cache(maxsize=10)
def load_config(key: str):
    print("经过非常耗时且复杂的计算得到config_dict")
    # 假如说这个字典每次都要从数据库里读取，或者说经过非常复杂且耗时的计算得到
    config_dict = {
        "database_url": "mysql://user:pass@localhost/db",
        "timeout": 30,
        "retry": 3,
    }
    return config_dict.get(key, "") + str()


database_url = load_config("database_url")
print("database_url", database_url)
database_url = load_config("database_url")
print("database_url", database_url)



def wraps(func):
    def decorator(wrapper):
        wrapper.__name__ = func.__name__
        wrapper.__doc__ = func.__doc__
        return wrapper

    return decorator


# @wraps 写装饰器的时候保留被 包装函数的__name__和__doc__,否则调试和文档会显示成wrapper
def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
    包装函数，调用原始函数并可在调用前和调用后添加自定义逻辑
        print(f"即将调用函数{func.__name__},参数为:args={args},kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"函数{func.__name__} 调用完毕,结果为:{result}")
        return result

    return wrapper


@my_decorator
def get_mysql(key: str):
    这是一个获取MYSQL的函数
    return "mysql"


get_mysql("db")
print(get_mysql.__name__)
print(get_mysql.__doc__)



def get_user(id: int) -> dict | None:
    return None


def names(users: list[dict]) -> list[str]:
    return []


import secrets, uuid

print(secrets.token_urlsafe(32))
print(uuid.uuid4())




# 在注册的时候 哈希密码
password = "my_secure_password".encode("utf-8")
# 生成盐值 rounds=12是安全基线
# round的意思是计算哈希迭代的次数 3
salt = bcrypt.gensalt(rounds=12)
# 使用盐值计算哈希值
hashed = bcrypt.hashpw(password, salt)
print(f"原始密码:{password.decode()}")
print(f"盐值:{salt}")
print(f"哈希结果:{hashed}")
print(f"哈希值的长度:{len(hashed)}字节")

# 在登录较验的时候，验证密码
login_password = "my_secure_password".encode("utf-8")
if bcrypt.checkpw(login_password, hashed):
    print(f"密码正确，登录成功")
else:
    print("登录失败")

import time

start = time.time()
salt_weak = bcrypt.gensalt(rounds=4)
hash_weak = bcrypt.hashpw(password, salt_weak)
time_weak = time.time() - start
print("time_weak", time_weak)

high_start = time.time()
salt_high = bcrypt.gensalt(rounds=12)
hash_high = bcrypt.hashpw(password, salt_high)
time_high = time.time() - high_start
print("time_high", time_high)
"""

import bcrypt

# bcrypt 的盐值存储在哈希结果中的
# 核心原理是哈希结果包含了盐值 成本因子 以及哈希值三部分
password = b"my_password"
salt = bcrypt.gensalt()
print(salt)
hashed = bcrypt.hashpw(password, salt)
print(hashed)


# $2b$12$wnzZcpfNNTK5l43MhnDssu
# $2b$12$wnzZcpfNNTK5l43MhnDssuV0LMHLaejHLOGgwnGOyFwvOGA/wKrlS
print(len("$2b$12$wnzZcpfNNTK5l43MhnDssu"))


def checkpw(password: bytes, hashed: bytes):
    """从哈希值中手工提取盐值，重新计算并比较"""
    # 从哈希字符串提供盐值，前29位
    # 前29位字节 算法4位 轮数2 $ 盐值22
    salt = hashed[:29]
    new_hash = bcrypt.hashpw(password, salt)
    return new_hash == hashed


print(bcrypt.checkpw(password, hashed))
