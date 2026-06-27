"""
# 使用装饰器生成为数据类，就自动生成__init__方法,__repr__方法，
# 自动生成 __str__（print 友好输出）和 __eq__（按字段值比较）。
@dataclass
class Point:
    x: float
    y: float


p1 = Point(1.0, 2.0)
p2 = Point(x=1.0, y=2.0)
print(p1)
print(p2)
print(p1 == p2)
print(p1 is p2)



class Point:
    x: float
    y: float

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point(x={self.x},y={self.y})"

    def __str__(self) -> str:
        return f"Point(x={self.x},y={self.y})"

    def __eq__(self, other):
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y


p1 = Point(1.0, 2.0)
p2 = Point(x=1.0, y=2.0)
print(p1)
print(p2)
print(p1 == p2)
print(p1 is p2)





@dataclass
class Person:
    name: str
    password: str = field(repr=False)
    age: int = 20
    tags: list[str] = field(default_factory=list)


p = Person("zhangsan", "123456")
print(p)


from dataclasses import dataclass, field


@dataclass
class Person:
    # 声明不赋值是实例属性
    name: str
    age: int = 20  # 可以设置默认值
    # 是的field()包裹的就是实例属性
    tags: list[str] = field(default_factory=list)
    password: str = field(default="", repr=False)
    name_length: int = field(init=False)
    # 类属性 （所有的实例共享）
    MAX_AGE: int = 150  # 常量通常使用大写
    species: str = "Human"  # 直接赋值就是类属性

    def __post_init__(self):
        self.name_length = len(self.name)


p1 = Person("Alice", password="123", tags=["smart"])
print(p1)
p2 = Person("Bob", password="456", tags=["ok"])
print(p2)
print(Person.age)
print(Person.MAX_AGE)
print(Person.species)

# js和python设计是不一样的
js 字典/对象  {} {name:"zhangsan"}
python 字典和对象完全不同 dict  Person实例


from dataclasses import dataclass, asdict, replace


@dataclass
class Point:
    x: int
    y: int


p = Point(1, 2)
# 把类的实例转成字典
print(asdict(p), type(p), type(asdict(p)))
# 创建修改x的副本，原实例不变
p2 = replace(p, x=3)
print(p2)


from dataclasses import dataclass, asdict, replace, field


# frozen=True 表示创建出来的是不可以实例
@dataclass(frozen=True)
class ImmutablePoint:
    x: int
    y: int


p1 = ImmutablePoint(1, 2)
print(p1)
#  Attribute "x" is read-only
# p1.x = 3


# 添加order=True参数事会自动成比较方法，就可以用来排序
@dataclass(order=True)
class Task:
    priority: int
    name: str = field(compare=False)  # compare=False此字典不参与排序


task1 = Task(2, "B")
task2 = Task(1, "A")
task3 = Task(3, "C")
print(sorted([task1, task2, task3], reverse=True))
"""

# 导入 dataclass 装饰器
from dataclasses import dataclass


# 数据库连接配置，各字段有合理默认值
@dataclass
class DatabaseConfig:
    host: str = "localhost"
    port: int = 5432
    username: str = "admin"
    password: str = ""
    database: str = "app_db"


# 只覆盖需要修改的字段
config = DatabaseConfig(host="db.example.com", username="app_user", password="secret")
print(config)


# 导入 dataclass 装饰器
from dataclasses import dataclass

# 统一 API 响应结构
@dataclass
class ApiResponse:
    success: bool
    data: dict
    message: str = ""
    code: int = 200

# 构造成功响应
resp = ApiResponse(
    success=True,
    data={"user_id": 123, "name": "Alice"},
    message="获取成功"
)
print(resp)