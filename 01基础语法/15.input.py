"""
name = input("请输入姓名:")
print(f"你好,{name}")


age_str = input("请输入你的年龄:")
age = int(age_str)
print(f"你的年龄是{age}")


# 用户输入的可能是非法的数字,所以需要进行异常捕获
try:
    # 获取到用户输入后要尽量先去除首尾的空格
    count = int(input("请输入数量: ").strip())
    print(f"数量:{count}")
except ValueError:
    print("请输入有效的整数")


import getpass

password = getpass.getpass("请输入密码: ")
print(f"密码为:{password}")


num = 100
print("请输入xx", num, sep="")
print(f"请输入xx{num}")


import getpass

print(getpass.getpass)

from getpass import getpass

print(getpass)
"""
