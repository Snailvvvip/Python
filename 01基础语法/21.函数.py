"""
def add(a, b):
    return a + b


print(add(1, 2))



# 位置参数与关键字参数
def user_info(name, age, city):
    print(name, age, city)


# 按位置传递参数
user_info("Lucy", 20, "Beijing")
# 按关键字传参数，顺序可打乱
user_info(name="Lucy", city="Beijing", age=20)


# 默认参数


def greet(name, msg="Hello"):
    print(f"{msg},{name}")


greet("Alice")
greet("Bob", msg="Hi")


# 规则 有默认值的参数必须写在无默认值的参数的后面
def foo(a, b=1):
    pass


# Non-default argument follows default argument
# def bar(a=1,b):
#    pass



# *args接收所有的位置参数，把所有的位置参数放在一个元组中
# **kwargs接收所有的关键字参数，把所有的关键字参数放在一个字典中
def log_call(*args, **kwargs):
    print("args", args)
    print("kwargs", kwargs)


# Positional argument cannot appear after keyword arguments
log_call(1, 2, 3, user_id=1, debug=True)

# def view(request,*args,**kwargs):

# 调用时解包


def create_user(name, age, city):
    return {"name": name, "age": age, "city": city}


data1 = ("Alice", 30, "Beijing")
data2 = {"name": "Alice", "age": 30, "city": "Beijing"}
# Arguments missing for parameters "age", "city"
# create_user(data)
# 把元组用*可以解包传递给参数

print(create_user(data1[0], data1[1], data1[2]))
# *data1的意思是对元组或列表进行解包并传递给函数，便于复用已有的数据结构
print(create_user(*data1))


print(create_user(name=data2["name"], age=data2["age"], city=data2["city"]))
## **data2的意思是把字典进行解包传递给函数，便于复用已有的数据结构
print(create_user(**data2))



def min_max(nums):
    return min(nums), max(nums)


# min_max返回的是元组，可以通过解包接收二个返回值
low, high = min_max([1, 3, 9])
print(low, high)


# 全局变量
count = 0


# "count" is unbound
def increment():
    # 声明要修改的全局变量
    global count
    # count=1
    count += 1
    count_in_increment = 1


increment()
increment()
print(count)
# "count_in_increment" is not defined
# NameError: name 'count_in_increment' is not defined
# 在函数外面是无法访问函数内容的声明的变量的
# print(count_in_increment)


# 传递参数的时候如何做？
# 项目中 优先使用参数和return 传递数据，少用global,需要共享状态的时候用类或配置对象


# 推荐使用参数传递数据
def add(a, b):
    return a + b


result = add(3, 4)
print(result)


# 需要共享状态时，一般会使用类来保存
class Counter:
    def __init__(self) -> None:
        # 在当前类的实例上self上添加一个属性count
        self.count = 0

    def increment(self):
        self.count += 1
        return self.count


count = Counter()
print(count.increment())
print(count.increment())

# 不推荐使用global修改全局变量
value = 0


def bad_increment():
    global value
    value += 1


# nonlocal 用于嵌套函数中，声明变量是“最近一层包裹作用域”(父级作用域)的变量，而不是全局变量。常用于闭包等内层函数想修改外层函数的变量时。
x = 1


def outer():
    x = 10

    def inner():
        nonlocal x
        x += 1
        return x

    inner()
    return x


print(outer())
print(x)



def sum(a, b):
    flag = True
    if flag:
        y = 10
        print(a, b, y)


sum(1, 2)

# for key, value in list: 没有作用域，那声明的 key ，value  是全局的？

lst = {"name": "Alice", "age": 16}
for key, value in lst.items():
    print(key, value)
# "key" is possibly unbound
# "value" is possibly unbound
#print(key, value)


if True:
    x = 10
print(x)
# 在Python中只 函数 类 模块会创建作用域， if for while with 不会创建作用域

for i in range(5):
    msg = "hello"
# "msg" is possibly unboundPylancereportPossiblyUnboundVariable
print(i, msg)


# 特殊 情况 while /if 未执行

while False:
    y = 100
# NameError: name 'y' is not defined
# print(y)
# Python是在运行时确定变量是否存在，而不是要编译时进行的作用域检查

# 例外 列表推导式
lst = [x for x in range(5)]
# NameError: name 'x' is not defined
# print(x)

for y in range(5):
    pass
# print(y)


if True:
    pass


# 当前已经登录的用户
current_user = {"username": "Alice", "is_authenticated": True}


def is_logged_in():
    return current_user.get("is_authenticated", False)


def require_login(delete_post):
    def wrapper(*args, **kwargs):
        print(f"检查用户{current_user.get('username','未知用户')}是否登录")
        if not is_logged_in():
            print(f"用户未登录，操作被拒绝")
            raise PermissionError("请先登录")  # js  throw Exception
        print(f"用户已经登录，正在执行...")
        return delete_post(*args, **kwargs)

    return wrapper


posts_db = {
    1: {"title": "第一篇文章", "author": "Alice"},
    2: {"title": "第二篇文章", "author": "Bob"},
}


# @require_login
def delete_post(post_id):
    print(f"尝试删除ID为{post_id}的帖子...")
    # posts_db不需要使用global声明，原因是没有对posts_db一身进行赋值操作，只是修改了它内部的内容
    if post_id in posts_db:
        deleted_post = posts_db.pop(post_id)
        print(f"帖子{deleted_post["title"]}已经被成功删除")
        return True
    else:
        print(f"帖子{post_id}不存在，无法删除")
        return False


delete_post = require_login(delete_post)

delete_post(1)


lst = [1, 2, 3]


def modify():
    # lst.append(4)
    lst = [5, 6, 7]


modify()
print(lst)

# 在Python中作用域规则
#  读/访问变量 会自动向外层作用域查找
#  赋值变量的话 默认会在当前作用域内创建新变量


add = lambda x, y: x + y
print(add(1, 2))


users = [{"name": "Alice", "score": 99}, {"name": "Bob", "score": 92}]
# users = [1, 4, 7, 2, 3]
sorted_users = sorted(users, key=lambda u: -1 * u["score"])
# TypeError: '<' not supported between instances of 'dict' and 'dict'
print(sorted_users)



# 在python中，也有闭包
# 闭包(closure) 是指在一个外部函数中定义的内部函数，该 内部函数引用了外部函数的变量，并且外部函数返回了这个内部函数
# 闭包=函数+引用的外部的变量
def outer():

    message = "hello"  # 外部函数的变量

    def inner():  # 内部函数
        print(message)  # 引用了外部函数的变量

    return inner


# 当执行完outer之后，按理说message是outer声明的内部变量，应该被 销毁，但是因为inner还引用它，所以message被保存下来了
func = outer()
func()


def mul(n):
    def multiply(x):
        return x * n

    return multiply


times2 = mul(2)
times3 = mul(3)
print(times2(5))
print(times3(5))
"""
