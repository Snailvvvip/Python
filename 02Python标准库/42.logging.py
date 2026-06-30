"""
# 设置全局日志级别为WARNING
logging.basicConfig(
    # 只记录INFO及以上的级别的日志
    level=logging.INFO,
    # 日志输出的格式 时间 级别 消息
    format="%(asctime)s - %(levelname)s - %(message)s",
    # 时间格式
    datefmt="%Y-%m-%d %H:%M:%S",
)
logging.debug("debug不会显示")
logging.info("info不会显示")
logging.warning("warning会显示")
logging.error("error会显示")
logging.critical("critical会显示")

# 创建名为__file__的自定义Logger
logger = logging.getLogger("app")
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
# 创建向控制台输出的处理器
stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)
# 为处理器设置日志格式
stream_handler.setFormatter(formatter)
# 将处理器添加到Logger上
logger.addHandler(stream_handler)
# 创建文件处理器
file_handler = logging.FileHandler("app.log", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(formatter)
# 将处理器添加到Logger上
logger.addHandler(file_handler)

logger.debug("只在文件中可见")
logger.info("控制台和文件中都可见")


import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


def divide(a, b):
    return a / b


try:
    divide(10, 0)
except Exception as e:
    # logger.exception("消息") 在 except 块中使用，自动附加堆栈跟踪。
    # logger.exception("除法运算出错")
    logger.error(e, exc_info=True)


import logging

from logging.handlers import RotatingFileHandler

logger = logging.getLogger("my_app")
logger.setLevel(logging.DEBUG)
# maxBytes指的是一个日志文件的最大体积，超时这个体积就会切分出一个新的文件来
handler = RotatingFileHandler("app.log", maxBytes=5, backupCount=5, encoding="utf-8")
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)
logging.info("logging 12345")
logger.info("logger 12345")
"""

import logging

# 如果你想全局设置使用logging
logging.basicConfig(
    # 只记录INFO及以上的级别的日志
    level=logging.INFO,
    # 日志输出的格式 时间 级别 消息
    format="%(name)s - %(asctime)s - %(levelname)s - %(message)s",
    # 时间格式
    datefmt="%Y-%m-%d %H:%M:%S",
)
# 这种写法永远不会使用
logging.info("debug不会显示")
# 如果你想只设置当前的模式内的日志使用logger
# __file__=D:\projects\python_system\1.python\42.logging.py
logger = logging.getLogger(__file__)
logger.setLevel(logging.DEBUG)
logger.info("debug不会显示")
