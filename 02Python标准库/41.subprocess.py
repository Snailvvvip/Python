import subprocess

"""
# 1.直接输出显示到终端
# 2. 通过cmd /c 执行dir命令(Windows的内置命令)
# dir不是一个独立的程序，必须通过cmd /c来调用
# 执行的不是shell
subprocess.run(["cmd", "/c", "dir"])


import sys

print(sys.executable)
# 用当前的python解释器执行代码
subprocess.run([sys.executable, "-c", "print('hello')"])


result = subprocess.run(
    ["ping", "-n", "2", "127.0.0.1"], capture_output=True, text=True, timeout=5
)
print(result.stdout)
print(result.returncode)


try:
    result = subprocess.run(
        ["cmd", "/c", "dir2"], capture_output=True, text=True, check=True
    )
    print(result.stdout)
except subprocess.CalledProcessError as e:
    print(f"命令执行失败:返回码：{e.returncode}")
except subprocess.TimeoutExpired:
    print(f"命令超时")


subprocess.run(
    #
    ["cmd", "/c", "dir2"],
    # 把标准输出重定向到空设备
    stdout=subprocess.DEVNULL,
    # 把错误标准输出重定向到空设备
    stderr=subprocess.DEVNULL,
)

import subprocess
import sys

proc = subprocess.Popen(
    # -c 是command的缩写，表示直接执行后面的字符串为python代码  python本来一来是跟一个python文件
    # -c 后的字符串会被python解释器当作代码执行，不执行文件，直接运行字符串代码，适合动态生成并执行代码
    # python -c "for i in range(3):print(i)"
    [sys.executable, "-c", "for i in range(3):print(i)"],
    # 创建stdout管道供主进程读取
    stdout=subprocess.PIPE,
    # 将stderr合并到stdout
    stderr=subprocess.STDOUT,
    # 输出以字符串形式返回
    text=True,
)
# 逐行读取子进程的实时输出
for line in proc.stdout:
    print("实时:", line, end="")
# 让主进程在此等待子进程执行完毕
proc.wait()
print("子进程返回码为", proc.returncode)
"""
import sys

user_input = "hello  & dir"
# subprocess.run(f"echo {user_input}", shell=True)


subprocess.run([sys.executable, "-c", f"print({user_input!r})"])

# !r 是python中 f-string的转换标志
# 作用是将变量插入到字符串之前，先对变量调用repr()函数，得到可打印的显示，并对特殊字符进行转义

user_input = "hello & dir"
print(f"print({user_input})")
print(f"print({user_input!r})")
import logging

logger = logging.getLogger(__name__)
logger.info("打印日志")
