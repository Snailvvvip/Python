"""
class User:
    # 构造方法，初始化实例属性 类似于js   constructor
    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email

    # 实例方法，返回用户显示字符串
    def display(self) -> str:
        return f"{self.name}<{self.email}>"


user = User("Alice", "alice@qq.com")
print(user.display())


class Order:
    tax_rate = 0.06

    def __init__(self, amount: float) -> None:
        self.amount = amount

    def set_number(self, number):
        self.number = number


order1 = Order(100)
order2 = Order(200)
print(order1.amount, order1.tax_rate)
order1.set_number(300)
print(order1.number)
order1.tax_rate = 0.1
print(order2.amount, order2.tax_rate)



class Account:
    def __init__(self, balance: float):
        # 单下划线表示内部属性，外部不应该直接访问
        self._balance = balance
        # 双下线划表示私有属性，外部无法直接访问 名称重整
        self.__private_name = "张三的账户"

    def get_private_name(self):
        return self.__private_name

    def withdraw(self, amount: float):
        if amount > self._balance:
            return False
        self._balance -= amount
        return True

    # 定义balance的属性的getter方法，获取余额
    @property
    def balance(self):
        return self._balance

    # 定义balance的属性的setter方法，设置余额
    @balance.setter
    def balance(self, value: float):
        if value < 0:
            raise ValueError("余额不能为负数")
        self._balance = value


account = Account(1000)
print(account.balance)
account.balance = 2000
print(account.balance)
print(account.get_private_name())
# print(account.__private_name)
# print(account._Account__private_name)#张三的账户



class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self):
        raise NotImplementedError


class Dog(Animal):
    def speak(self):
        return f"{self.name}:汪汪汪"


dog = Dog("旺财")
print(dog.speak())



class Notifier:
    def send_message(self):
        raise NotImplementedError


class EmailNotifier(Notifier):
    def send_message(self):
        return "Sending email notification"


class SMSNotifier(Notifier):
    def send_message(self):
        return "Sending SMS notification"


class PushNotifier(Notifier):
    def send_message(self):
        return "Sending Push notification"


def notify(entity: Notifier):
    print(entity.send_message())


notifiers = [EmailNotifier(), SMSNotifier(), PushNotifier()]
for n in notifiers:
    notify(n)



# 定义 Order 类，实现 __str__ 便于调试
class Order:
    def __init__(self, order_id: int):
        self.order_id = order_id

    # print(obj) 时调用，返回友好字符串
    def __str__(self) -> str:
        return f"str Order({self.order_id})"

    def __repr__(self) -> str:
        return f"repr Order({self.order_id})"


# 创建 Order 实例
order = Order(12345)
print(order)


# 除了普通实例方法（第一个参数是 self），类还可以有类方法和静态方法。


class User:
    def __init__(self, name: str, age: int | None = None) -> None:
        self.name = name

    # 实例方法，第一个参数是类的实例
    def get_name(self):
        return self.name

    # Instance methods should take a "self" parameter
    # 类方法的第一个参数是当前类本身
    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)

    # 静态方法，与当前类和实例无关的方法
    @staticmethod
    def is_valid_email(email: str) -> bool:
        return "@" in email


user1 = User("张三")
print(user1.get_name())
user2 = User.from_dict({"name": "李四"})
print(user2.get_name())
print(User.is_valid_email("wangwu@qq.com"))


user3 = User(name="赵六")
print(user3.get_name())
chen_dict = {"name": "陈七", "age": 25}
user4 = User(name=chen_dict["name"], age=chen_dict["age"])
user5 = User(**chen_dict)
# 类方法做工厂函数批量造实例的时候用  静态方法 用做工具封装和类本身关系不大


from abc import ABC, abstractmethod


# 抽象的基类，约定子类必须实现pay方法  Abstract Base Class
class Payment(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass


class Alipay(Payment):
    def pay(self, amount: float) -> str:
        return "ok"


alipay = Alipay()
print(alipay.pay(100))



# 上下文管理器
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
        self.__xx = None

    # 进入with块时调用方法
    def __enter__(self):
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file

    # 离开with块时调用的方法，包括异常处理
    def __exit__(self, exc_type=None, exc_val=None, exec_tb=None):
        if self.file:
            self.file.close()


file_manager = FileManager("test.txt", "w")
file = file_manager.__enter__()
file.write("world")
file_manager.__exit__(file_manager)


with file_manager as f:
    f.write("hello world")
"""


# MRO  Method Resolution Order 方法解析顺序 决定多继承的时候属性和方法从哪个父类查找的顺序
# 核心原则 C3线性算法
# 1. 子类永远在父类前面
# 2. 父类顺序按定义顺序 从左到右
# 3. 保持单调性(子类的MRO不能改变父类的MRO)
class A:
    def show(self):
        print("A")


class B:
    def show(self):
        print("B")


class C(A, B):
    pass


class D(B, A):
    pass


print(C.__mro__)
c = C()
c.show()
print(D.__mro__)
d = D()
d.show()


# 复杂的菱形继承
class GrandParent:
    def show(self):
        print("GrandParent")


class ParentA(GrandParent):
    def show(self):
        print("ParentA")


class ParentB(GrandParent):
    def show(self):
        print("ParentB")


class Child(ParentA, ParentB):
    pass


# (<class '__main__.Child'>, <class '__main__.ParentA'>, <class '__main__.ParentB'>, <class '__main__.GrandParent'>, <class 'object'>)
# Child
print(Child.__mro__)
child = Child()
child.show()
