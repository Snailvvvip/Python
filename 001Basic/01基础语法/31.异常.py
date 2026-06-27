"""
try:
    user_input = input("请输入一个数字:")
    age = int(user_input)
    age = 100 / age
    print(age)
except ValueError:
    print("请输入数字")
except ZeroDivisionError:
    print("输入不能为0")
except Exception:
    print("其它的未知错误")
finally:
    print("结束了，不管是成功了还是发生任何错误都会执行")


# 导入logging模块，用于日志记录
import logging

# 获取当前模块的logger对象
logger = logging.getLogger(__name__)


# 捕获具体业务异常和通用异常
# 定义一个用户不存在的异常类，继承自Exception
class UserNotFoundError(Exception):
    pass


# 定义一个获取用户数据的函数
def fetch_user(user_id):
    # 伪实现：如果用户id为1则存在，否则抛异常
    if user_id == 1:
        # 如果用户id等于1，返回用户信息字典
        return {"id": 1, "name": "用户A"}
    else:
        # 否则抛出用户不存在异常
        raise UserNotFoundError()


# 定义用于获取用户信息并处理异常的函数
def get_user(user_id):
    try:
        # 调用fetch_user函数获取用户数据
        data = fetch_user(user_id)
        # 如果获取成功，返回数据和200状态码
        return {"data": data}, 200
    # 捕获用户不存在的异常
    except UserNotFoundError:
        # 返回错误信息和404状态码
        return {"error": "用户不存在"}, 404
    # 捕获其他未知异常
    except Exception:
        # 记录异常堆栈信息
        logger.exception("未知错误")
        # 返回服务器错误信息和500状态码
        return {"error": "服务器错误"}, 500


# 打印获取用户id为1的结果，应该返回200
print(get_user(1))  # 应该返回200
# 打印获取用户id为2的结果，应该返回404
print(get_user(2))  # 应该返回404


try:
    file = open("test.txt", encoding="utf-8")
except FileNotFoundError:
    print(f"文件不存在")
else:
    print("仅在无异常时执行", file.read())
finally:
    file.close()
    print("无论是否有异常都会执行")



# 定义一个数据库类 DB
class DB:
    # 初始化方法，定义用户数据
    def __init__(self):
        # 设置一个包含两个用户信息的字典
        self.users = {1: {"id": 1, "name": "Alice"}, 2: {"id": 2, "name": "Bob"}}

    # 查找用户的方法，根据用户ID返回用户数据
    def find(self, user_id):
        # 从 users 字典中获取对应 user_id 的用户数据
        return self.users.get(user_id)


# 自定义一个异常类 UserNotFoundError，继承自 Exception
class UserNotFoundError(Exception):
    # 占位符，表示无需额外实现
    pass


# 创建 DB 的实例，赋值给变量 db
db = DB()


# 定义获取用户信息的方法，输入参数为用户 ID，类型为 int
def get_user(user_id: int):
    # 判断用户 ID 是否小于等于 0
    if user_id <= 0:
        # 如果用户 ID 小于等于 0，抛出 ValueError 异常
        raise ValueError("用户 ID 必须大于 0")
    # 调用 db 的 find 方法查找用户
    user = db.find(user_id)
    # 判断用户是否存在
    if not user:
        # 如果用户不存在，抛出 UserNotFoundError 异常
        raise UserNotFoundError(f"用户 {user_id} 不存在")
    # 返回找到的用户信息
    return user


print(get_user(1))
print(get_user(5))


import logging

logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)
# logger.debug()
# logger.info()
# logger.warning()
# logger.error()


class DatabaseError(Exception):
    pass


def process(data):
    try:
        if data:
            print(data)
        else:
            raise DatabaseError("数据库操作失败")
    except DatabaseError:
        print("一般来说在这里我们还是要做一些处理的，比如记录日志")
        raise


raw = ""
try:
    process(raw)
except DatabaseError:
    logger.error("数据库操作失败", exc_info=True)


import logging

logging.basicConfig(level=logging.ERROR)


class BusinessError(Exception):
    pass


def order_service():
    try:
        raise OSError("库存系统连接失败")
    except OSError as e:
        # 包装底层的OSError形成异常链
        raise BusinessError("下单失败") from e


try:
    order_service()
except BusinessError as e:
    print(f"捕获到业务异常", e)
    print(f"底层错误原因:", e.__cause__)


e = OSError("库存系统连接失败")

# BusinessError("下单失败") from e
b = BusinessError("下单失败")
b.__cause__ = e



# 项目业务异常基类
class AppError(Exception):
    pass


# 用户不存在异常
class UserNotFoundError(AppError):
    pass


# 支付失败异常，携带订单 ID
class PaymentFailedError(AppError):
    def __init__(self, order_id: str, reason: str):
        self.order_id = order_id
        self.reason = reason
        super().__init__(f"Order {order_id} payment failed: {reason}")


try:
    raise UserNotFoundError("用户不存在")
except UserNotFoundError as e:
    print(f"Caught UserNotFoundError: {e}")
try:
    raise PaymentFailedError("12345", "余额不足")
except PaymentFailedError as e:
    print(f"Caught PaymentFailedError: {e}, order_id: {e.order_id}, reason: {e.reason}")

"""

# 业务层抛自定义异常，入口统一映射 HTTP 状态码


class UserNotFoundError(Exception):
    pass


## service业务层
def get_user(user_id: int):
    # 简单模拟业务逻辑
    if not isinstance(user_id, int) or user_id <= 0:
        raise ValueError("user_id 必须为正整数")
    if user_id != 1:
        raise UserNotFoundError(f"用户 {user_id} 未找到")
    # 假设只有id为1的用户存在
    return {"id": 1, "name": "张三"}


# api 接口层 = controller层=路由层
def get_user_api(user_id: int):
    try:
        # 假设 get_user 是业务逻辑层的方法，可能抛出 UserNotFoundError 或 ValueError
        return {"data": get_user(user_id)}
    except UserNotFoundError as e:
        # 用户未找到，返回 404
        return {"error": str(e)}, 404
    except ValueError as e:
        # 参数非法，返回 400
        return {"error": str(e)}, 400
    except Exception as e:
        # 其他未知异常，返回 500
        return {"error": "Internal Server Error: " + str(e)}, 500


print(get_user_api(1))
