"""
import readline
from pathlib import Path

# 定义历史文件路径(存放在用户的主目录下面)
# Path.home()返回当前用户的主目录路径对象 /运算符用于拼接路径
# Path对象支持/运算符的重载，比字符串拼接更安全（自动处理路平台的\和/的问题）
HISTORY = Path.home() / ".history"
print(HISTORY)
# 启动时加载历史
# 若历史文件已经存在则读取历史文件
if HISTORY.exists():
    # 从文件加载命令历史到内存中
    readline.read_history_file(HISTORY)

try:
    name = input("你叫什么名字?")
    print(f"你好,{name}")
    # 手动将输入到历史中
    # readline.add_history(f"name: {name}")
finally:
    # 退出时保存历史
    # 将内存里的命令历史写入到文件中
    readline.write_history_file(HISTORY)


import readline

COMMANDS = ["help", "exit", "list", "show1", "show2", "show3"]


# 定义Tab补全回调函数
def completer(text, state):
    # 筛选以当前的输入开头的命令
    options = [cmd for cmd in COMMANDS if cmd.startswith(text)]
    # 返回第state个匹配项，无更多返回时返回None
    return options[state] if state < len(options) else None


# 注册补全函数
readline.set_completer(completer)
# 将Tab键绑定到补全功能
readline.parse_and_bind("tab: complete")

# 开始一个无限循环，持续读取用户的输入
while True:
    user_input = input("请输入命令： ")
    if user_input == "exit":
        break
    elif user_input == "help":
        print("可用的命令:", ",".join(COMMANDS))
    elif user_input == "list":
        print("正在列出命令")
    elif user_input == "show":
        print("正在显示命令")
    else:
        print("未知命令")


import readline
from pathlib import Path

HISTORY = Path.home() / ".mycli_history"
COMMANDS = ["help", "exit", "hello"]
if HISTORY.exists():
    readline.read_history_file(HISTORY)


# readline库的补全函数的回调函数，表示返回第几个匹配项
def completer(text, state):
    #  state =0 :  返回第一个匹配
    #  state =1 :  返回第二个匹配
    #  state =2 :  返回第三个匹配
    options = [cmd for cmd in COMMANDS if cmd.startswith(text)]
    return options[state] if state < len(options) else None


# 执行过程
# 用户输入he 后按tab键
# readline内部循环调用completer('he',0) 返回 help
# readline内部循环调用completer('he',1) 返回 hello
# readline内部循环调用completer('he',2) 返回 None 停止 了
# 这样设计可以让补全函数无状态，readline通过传入state控制迭代
# 每次只要求返回第N个匹配项，不需要一次全部返回


def completer(text):
    options = [cmd for cmd in COMMANDS if cmd.startswith(text)]
    for opt in options:
        yield opt
    yield None


# readline的内部
gen = completer("he")
state = 0
while True:
    result = next(gen)
    if result is None:
        break
    state += 1

# 注册补全函数
readline.set_completer(completer)
# 将Tab键绑定到补全功能
readline.parse_and_bind("tab: complete")
# 开始一个无限循环，持续读取用户的输入
while True:
    try:
        line = input(">>>").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        break
    if not line:
        continue
    if line == "exit":
        break
    elif line == "help":
        print("可用的命令:", ",".join(COMMANDS))
    elif line == "hello":
        print("你好")
    else:
        print("未知命令")
readline.write_history_file(HISTORY)
print("再见")

"""

# from pathlib import Path
import os
import sys


class Path:
    _flavour = "\\" if sys.platform == "win32" else "/"

    def __init__(self, path) -> None:
        self.path = path

    def __truediv__(self, other):
        return Path(self.path + Path._flavour + other)

    def __repr__(self) -> str:
        return self.path


# Operator "/" not supported for types "Path" and "Literal['bbb']
# /指的是在当前的路径后面拼接路径
HISTORY = Path("aaa") / "bbb" / "ccc"
print(HISTORY)
# home = "C:\Users\rensh"
# C:\Users\rensh\aaa\bbb"


# 比如  hello help
# 输入he  按tab 这个时候会自动补全 hel
import logging

logger = logging.getLogger(__name__)
logger.info("打印日志")