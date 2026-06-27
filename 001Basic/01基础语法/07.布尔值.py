"""
is_active = True
is_deleted = False

print(type(is_active))  # <class 'bool'>


age = 20
has_ticket = True
print(age >= 18 and has_ticket)
print(age < 18 or has_ticket)
print(not has_ticket)


# and左侧为假的时候不再计算右侧
user = None
# and左侧为假的时候,右侧不再计算,可以避免空值报错
if user and user.is_active:
    print("用户有效")


# or 左侧为真的时候不再算右侧
def f():
    print("右侧计算")


x = True
if x or f():
    print("左侧为真,右侧不计算")

y = False
if y or f():
    print("左侧为假,右侧需要计算")


# 比较运算的结果是布尔值 == != > < >= <=
score = 85
print(score >= 60)
print(score == 100)
print(score is 100)


a = "aaa" * 100000
b = "aaa" * 100000
print(a == b)
print(a is b)


# 在if  while等布尔值上下文中,非布值也会当成真假来用
# 假值Falay False None 0 0.0 "" '' [] () {}
# 真值Truthy 其它全部为真值

name = ""
items = []
if name:
    print("有名字")
if items:
    print("有数据")
else:
    print("没数据")

data = None
if data:
    print("有内容")


status = "paid"
if status == "paid":
    message = "已支付"
elif status == "pending":
    message = "待支付"
else:
    message = "未知状态"
print(message)
"""

## any all
# all(可迭代对象) 全部为真的时候才返回True
fields = ["alice", "alice@qq.com", "13800000000"]
all_filled = all(bool(field) for field in fields)
print(all_filled)

# any(可迭代对象) 有一个为真的时候就返回True
fields = ["alice", "", "13800000000"]
any_filled = any(bool(field) for field in fields)
print(any_filled)

print(True == 1)
print(int(True))
