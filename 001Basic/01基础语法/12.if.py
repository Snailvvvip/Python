"""
age = 20
if age >= 18:
    print("已成年")


is_active = False
if is_active:
    print("账号正常")
else:
    print("账号停用")
# 在python是没有所谓的块级作用域,这个和js是不一样的
status_code = 404
if status_code == 200:
    message = "成功"
elif status_code == 404:
    message = "资源不存在"
elif status_code >= 500:
    message = "服务器端错误"
else:
    message = "其它未知错误"
print(message)


# 缩进 在python中用缩进表示代码块(通常是4个空格)
# if的下一行必须缩进 否则 会报错
if False:
    print("在if块内")
print("在if块外面")

# 条件表达式
# if后面的条件最终会被当作布尔值来判断
role = "admin"
user_id = 123
if role == "admin" or user_id == 1:
    print("有管理权限")
if role not in ("guest", "banned"):
    print("允许访问")
items = []
if items:
    print("有数据")
else:
    print("无数据")

# 三元表达式   is_vip?0.8:1.0
is_vip = True
discount = 0.8 if not is_vip else 1.0
print(discount)
enabled = False
label = "启用" if enabled else "禁用"
print(label)
"""

role = 3
if role not in (1, 2):
    print(1, role)
if not role in (1, 2):
    print(2, role)
