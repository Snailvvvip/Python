"""
# 普通父类，方法体为空占位
class Animal:
    def make_sound(self) -> str:
        return ""


# 子类只实现了 make_sound
class Dog(Animal):
    def make_sound(self) -> str:
        return "Woof!"

    # 忘记实现 move()，程序不会报错


# 实例化不会报错
dog = Dog()
# 调用未实现的方法会出错
print(dog.move())


from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def move(self):
        pass


class Dog(Animal):
    def make_sound(self):
        "Woof"

    def move(self):
        "Running"


dog = Dog()


# 导入抽象基类相关组件
from abc import ABC, abstractmethod


# 定义抽象动物类
class Animal(ABC):
    # 抽象方法：子类必须实现
    @abstractmethod
    def make_sound(self) -> str | None:
        pass

    # 普通方法：有默认实现
    def sleep(self):
        return "正在睡觉..."


# 子类实现抽象方法
class Dog(Animal):
    # Method "make_sound" overrides class "Animal" in an incompatible manner
    # Return type mismatch: base method returns type "None", override returns type "Literal['Woof!']"
    def make_sound(self):
        return "Woof!"


# 创建子类实例
dog = Dog()
print(dog.make_sound())
print(dog.sleep())


# 导入抽象基类和数学模块
from abc import ABC, abstractmethod
import math


# 图形抽象基类
class Shape(ABC):
    # 子类必须实现面积计算
    @abstractmethod
    def area(self) -> float:
        pass

    # 子类必须实现周长计算
    @abstractmethod
    def perimeter(self) -> float:
        pass

    # 普通方法，调用抽象 area()
    def describe(self) -> str:
        return f"面积: {self.area():.2f}"


# 矩形实现
class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


# 圆形实现
class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


# 创建矩形并输出描述
rect = Rectangle(5, 3)
print(rect.describe())

circle = Circle(5)
print(circle.describe())


from abc import ABC, abstractmethod


class Plugin(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass
    @name.setter
    def set_name(self,value):
       pass


class JSONPlugin(Plugin):
    @property
    def name(self) -> str:
        return "json"


j = JSONPlugin()
print(j.name)
"""

# 导入抽象基类相关组件
from abc import ABC, abstractmethod


# 支付策略抽象基类
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass


# 信用卡支付实现
class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number: str):
        self.card_number = card_number

    def pay(self, amount: float) -> bool:
        print(f"信用卡 {self.card_number[-4:]} 支付 ${amount}")
        return True


# 支付宝支付实现
class AlipayPayment(PaymentStrategy):
    def __init__(self, account: str):
        self.account = account

    def pay(self, amount: float) -> bool:
        print(f"支付宝 {self.account} 支付 ${amount}")
        return True


# 结账类，依赖抽象策略而非具体实现
class Checkout:
    def __init__(self, strategy: PaymentStrategy):
        self.strategy = strategy

    def pay(self, amount: float) -> bool:
        return self.strategy.pay(amount)


# 使用信用卡策略
checkout = Checkout(CreditCardPayment("1234567890123456"))
checkout.pay(99.99)

# 运行时切换为支付宝策略
checkout = Checkout(AlipayPayment("user@example.com"))
checkout.pay(99.99)


from abc import ABC, abstractmethod


class Plugin(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @name.setter
    def set_name(self, value):
        pass
