"""
count = 1
# while是条件为真的时候重复执行代码块,条件变假的时候退出,适合次数不确定,真到某条件成立的时候的场景
while count <= 5:
    print(count)
    count += 1


n = 0
while n < 10:
    n += 1
    if n % 2 == 0:  # 跳过偶数
        continue  # 跳过本次剩余代码,进入下一轮
    if n > 5:  # 大于5的时候跳出while循环
        break  # 立即结束整个循环
    print(n)



while True:
    choice = input("输入q退出:")
    if choice == "q":
        break
    print(f"你输入了:{choice}")
"""


def call_api():
    print("call_api")
    return False


# 重试直到成功
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    ok = call_api()
    if ok:
        break
    attempts += 1
# 遍历集合优先 for：while index < len(lst) 易错，用 for item in lst

lst = [1, 2, 3, 4, 5]
for item in lst:
    print(item)

index = 0
while index < len(lst):
    print(lst[index])
    index += 1
