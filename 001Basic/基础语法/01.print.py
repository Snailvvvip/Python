"""
print("hello world")
print(100, 3.14, True)
name = "Alice"
age = 25
print("姓名", name, "年龄", age)


print("年", "月", "日", sep="-")
print("A", "B", "C", sep=",")

print("hello", end=" ")
print("world")


name = "Bob"
age = 20
score = 95.567
print(f"姓名:{name},年龄:{age}")
print(f"明年的年龄:{age+1}")
print(f"分数:{score:.1f}")
print(f"分数:{score:.2f}")


import logging

# 设置日志的输出级别最低为info  debug info warning error
logging.basicConfig(level=logging.INFO)
logging.info("服务器启动")
logging.error("数据库连接失败")
INFO:root:服务器启动
ERROR:root:数据库连接失败
"""
