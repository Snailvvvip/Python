"""
# 函数参数和返回值注解
def greet(name: str) -> str:
    return f"hello,{name}"


def calculate_area(radius: float) -> float:
    return 3.14 * radius**2


# 变量类型注解
name: str = "Alice"
count: int = 0
items: list[str] = ["a", "b", "c"]


def process_numbers(numbers: list[int]) -> list[float]:
    return [x * 1.5 for x in numbers]


def get_student_grades() -> dict[str, int]:
    return {"Alice": 90}


def get_pos() -> tuple[float, float, int]:
    return (40.0, 50.0, 60)


def get_unique_items(items: list[str]) -> set[str]:
    return set(items)


from typing import Optional, Union, Callable, Literal


# def find_user(user_id: int) -> Optional[str]:
def find_user(user_id: int) -> str | None:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)


find_user(1)
find_user(3)


# def process_value(value: Union[int,float,str]) -> str:
def process_value(value: int | float | str) -> str:
    return str(value)


# 函数类型
# Callable[[int,int],int]  约束的是函数的参数类型和返回值类型
# [int,int] 表示参数列表，里面可能有多个参数
# int表示返回值是int类型
def apply_operation(
    numbers: list[int], operation: Callable[[int, int], tuple[int, int]]
) -> list[int]:
    return [operation(x, x)[0] for x in numbers]


result = apply_operation([1, 2, 3], lambda x, y: (y, x))
print(result)


def set_status(status: Literal["active", "inactive", "pending"]) -> None:
    print(f"Status: {status}")


set_status("active")


from typing import TypeVar

# 声明泛型类型变量T
# 左边的T是一个python的变量名，用于在代码中引用这个类型变量
# 右边的T是一个字符串，用来表示类型变量内部的名称，主要用于调试输出，错误消息类型签名的显示
T = TypeVar("T")
C = TypeVar("C")


def first_element(items: tuple[T, C]) -> tuple[C, T]:
    return (items[1], items[0])


# 如果这样使用，T会被 推断为整形
print(first_element((1, 2)))
# 如果这样传递参数，T会被 推断为字符串
print(first_element(("a", "b")))


from typing import Generic, TypeVar

# 声明类型变量T
T = TypeVar("T")


# 定义泛型栈，T用来表示元素的类型
class Stack(Generic[T]):
    def __init__(self) -> None:
        self.items: list[T] = []

    def push(self, item: T):
        self.items.append(item)

    def pop(self) -> T:
        return self.items.pop()


stack = Stack()
stack.push(1)
stack.push("b")
stack.push("c")
element = stack.pop()
print(element)
element = stack.pop()
print(element)
element = stack.pop()
print(element)


# 按条件筛选用户，返回结果和数量
def filter_users(
    users: list[dict[str, str]],
    filters: dict[str, str] = {}
) -> tuple[list[dict[str, str]], int]:
    """按条件筛选用户，返回筛选结果和数量。"""
    # 保留满足所有筛选条件的用户
    result = [
        user for user in users
        if all(user.get(k) == v for k, v in filters.items())
    ]
    # 返回结果列表和匹配数量
    return result, len(result)

# 构造测试用户数据
users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
]
# 筛选 role 为 admin 的用户
filtered, count = filter_users(users, {"role": "admin"})
print(f"找到 {count} 个管理员: {filtered}")
"""