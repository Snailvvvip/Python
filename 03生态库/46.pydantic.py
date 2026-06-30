"""
class User(BaseModel):
    id: int
    name: str
    age: int = 18


user = User(id=1, name="Alice")
print(user)
print(user.name)
print(user.age)


try:
    # validation error for User
    #
    User(id=100, name="Bob")
except Exception as e:
    # Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='aaa', input_type=str]
    print(e)



class Product(BaseModel):
    name: str
    price: float
    tags: list[str] = []
    in_stock: bool | None = None


p = Product(name="苹果", price=3.5, tags=["水果", "新鲜"])
print(p.name, p.price, p.tags)


from pydantic import PositiveInt


class Person(BaseModel):
    name: str
    age: PositiveInt


try:
    Person(name="张三", age=-100)
except Exception as e:
    print(e)


from pydantic import BaseModel, Field


class Product(BaseModel):
    # ...代表这个字段是必填项，最小长度 最大长度
    name: str = Field(..., min_length=1, max_length=50)
    # 必填  大于0小于等于1000
    price: float = Field(..., gt=0, le=1000)
    # 可选 最大长度是200
    description: str = Field(default="", max_length=200)


Product(name="手机", price=1000)



from typing import Annotated
from pydantic import BaseModel, Field


# Annotated是给类型添加额外的元数据，pydantic用它来实现校验
# Annotated[类型，元数据1，元数据2...]
# V1 字段名:类型=Field()  V2 字段名: Annotated[类型,Field()]
class Product(BaseModel):
    name: Annotated[str, Field(..., min_length=1, max_length=50)]
    price: Annotated[float, Field(..., gt=0, le=1000)]


Product(name="手机", price=10000)


from typing import Annotated, get_type_hints
from pydantic import BaseModel, Field, BeforeValidator, AfterValidator


def to_upper(v: str) -> str:
    print("to_upper")
    return v.upper()


def add_prefix(v: str) -> str:
    print("add_prefix")
    return "prefix" + v


def validate_positive(v: int) -> int:
    if v <= 0:
        raise ValueError("必须大于0")
    return v


class User(BaseModel):
    # 元数据有顺序限制吗， 我看老师给BeforeValidator 放Field前面了
    # 顺序是这样的 先走BeforeValidator
    #   BeforeValidator 如果有多个话，从右向左执行 先走add_prefix 再走to_upper
    # 走完BeforeValidator再进行验证
    # BeforeValidator主要是用来做值修改和转换的，也可能用来做校验（但不推荐）
    # 一个Annotated可以传入多个Field,但只有第一个Field生效，后面就忽略掉了
    # AfterValidator接收已经处理的值，通常不修改值，只校验，校验如果通过返回原值，校验如果不通过抛出异常
    # Annotated 本身只是数据的容器，真正所有的处理都是由pydantic完成的
    name: Annotated[
        str,
        BeforeValidator(to_upper),
        BeforeValidator(add_prefix),
        Field(min_length=2),
    ]
    age: Annotated[int, AfterValidator(validate_positive)]


u = User(name="b", age=-1)
print(u.name)

hints = get_type_hints(User, include_extras=True)
name_hint = hints["name"]
# print(name_hint.__origin__)
# print(name_hint.__metadata__)
# print(name_hint.__metadata__[0])
# for meta in name_hint.__metadata__:
#    print(meta)

# Annotated 是如何识别 Field的 ，Field 是 pydantic 里面的吧
# Annotated本身不识别任何东西，是pydantic主动遍历元数据列表并提取Field实例的


from typing import Annotated, Optional, Any, get_type_hints, get_args, get_origin


## ... 是python中的省略号，表示没有默认值 ，必填的
class FieldInfo:
    def __init__(self, default: Any = ..., min_length: Optional[int] = None):
        self.default = default
        self.min_length = min_length
        self.is_required = default is ...

    def validate(self, value: Any):
        if self.is_required and value is None:
            raise ValueError(f"必须提供值")
        if self.min_length is not None and len(value) < self.min_length:
            raise ValueError(f"长度不能小于{self.min_length}")
        return value


def Field(default: Any = ..., min_length: Optional[int] = None):
    return FieldInfo(default=default, min_length=min_length)


class BeforeValidator:
    def __init__(self, func) -> None:
        self.func = func


class AfterValidator:
    def __init__(self, func) -> None:
        self.func = func


class BaseModel:
    def __init__(self, **kwargs) -> None:
        # 获取所有的类型注解(包含Annotated元数据)
        hints = get_type_hints(self.__class__, include_extras=True)
        for field_name, field_type in hints.items():
            value = kwargs.get(field_name)
            # 处理该字段(应用Before/After/Field)
            procesed_value = self._process_field(field_name, field_type, value)
            setattr(self, field_name, procesed_value)

    def _process_field(self, field_name, field_type, value):
        validators = self._extract_validators(field_type)
        # 1.执行所有的BeforeValidator
        for before in reversed(validators["before"]):
            print(f"执行{before.func.__name__}")
            value = before.func(value)
        # 2.执行Field
        if validators["field"]:
            print(f"执行field校验")
            value = validators["field"].validate(value)

        for after in validators["after"]:
            print(f"执行{after.func.__name__}")
            value = after.func(value)
        return value

    def _extract_validators(self, field_type):
        results = {
            "before": [],  # 前置转换器
            "field": None,  # Field约束
            "after": [],  # 后置校验器
        }
        # 获取元数据列表(跳过第一个参数-原始类型)
        metadata = get_args(field_type)[1:]
        for meta in metadata:
            if isinstance(meta, BeforeValidator):
                results["before"].append(meta)
            elif isinstance(meta, AfterValidator):
                results["after"].append(meta)
            elif isinstance(meta, FieldInfo):
                # 如果有多个field的话，我们只取第一个
                if results["field"] is None:
                    results["field"] = meta
        return results


# from pydantic import BaseModel, BeforeValidator, AfterValidator, Field


def before_validator1(v: str) -> str:
    print("before_validator1")
    return v


def before_validator2(v: str) -> str:
    print("before_validator2")
    return v


def after_validator1(v: str) -> str:
    print("after_validator1")
    return v


def after_validator2(v: str) -> str:
    print("after_validator2")
    return v


class User(BaseModel):
    name: Annotated[
        str,
        BeforeValidator(before_validator1),
        BeforeValidator(before_validator2),
        AfterValidator(after_validator1),
        AfterValidator(after_validator2),
        Field(..., min_length=2),
    ]


u = User(name="Bob")
print(u.name)


before_validator1
before_validator2
执行field校验
after_validator1
after_validator2
Bob






class User(BaseModel):
    name: str
    password: str

    @field_validator("password")
    @classmethod
    def password_not_short(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("密码至少6位")
        return v


u = User(name="Alice", password="123456")
print(u)

try:
    User(name="Bob", password="123")
except Exception as e:
    print("验证失败", e)


from pydantic import BaseModel, field_validator, model_validator


class Form(BaseModel):
    password: str
    repassword: str

    # mode=after 表示所有的字段验证完成后执行
    # 模型验证器可以实现跨字段验证
    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.repassword:
            raise ValueError("两次输入的密码不匹配")
        return self


try:
    Form(password="abc", repassword="abcd")
except Exception as e:
    print(f"验证失败", e)


from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    age: int = 18


# u = User(id=1, name="Bob", age=20)
# 把实例转成字典
# user_dict = u.model_dump()
# print(user_dict, type(user_dict))

# user_json = u.model_dump_json()
# print(user_json, type(user_json))


data = {"id": 1, "name": "Alice", "age": 18}
# 从字典解析为pydantic模型实例，内部会自动进行数据校验
user = User.model_validate(data)
print(user, type(user))

json = '{"id": 1, "name": "Alice", "age": 18}'
user2 = User.model_validate_json(json)
print(user2, type(user2))


# user.model_dump() 和 dict(user) 有啥区别么
# user.model_dump()是把pydantic模型的实例转转成字典
# dict(user)
# model_dump 是pydantic提供的方法，而dict是python内置的协议
# model_dump功能更强大可以字段过滤，还可以实现配置控制
print(user.model_dump())
print(dict(user))



# 导入 TypeAdapter
from pydantic import TypeAdapter

adapter = TypeAdapter(list[int])
result = adapter.validate_python([1, 2, 3])
print(result)

result = adapter.validate_json("[4, 5, 6]")
print(result)


adapter = TypeAdapter(dict[str, int])
result = adapter.validate_python({"a": 1})
print(result)

result = adapter.validate_json('{"b":2}')
print(result)



from pydantic import TypeAdapter

adapter = TypeAdapter(list[str])
data = ["a", "b", "c"]
# 转成字典 对于列表来说就是列表本身
dumped = adapter.dump_python(data)
print(dumped, type(dumped))

json_str = adapter.dump_json(data).decode()
print(json_str, type(json_str))


from pydantic import BaseModel, ConfigDict


class User(BaseModel):
    # 禁止创建后修改字段
    model_config = ConfigDict(frozen=True, extra="forbid")
    id: int
    name: str


user = User(id=1, name="Alice")
print(user)

try:
    # user.name = "Bob"
    user.age = 100
except Exception as e:
    print(e)

"""

# 导入 BaseModel
from pydantic import BaseModel


# 父类：人
class Person(BaseModel):
    name: str
    age: int


class Employee(Person):
    employee_id: str


Employee(name="Bob", age=19, employee_id="N001")
