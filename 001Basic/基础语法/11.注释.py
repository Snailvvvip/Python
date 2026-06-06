# 单行注释
print("hello")

# 多行注释1
# 多行注释2
# 多行注释3


# 配置区
# DATABASE_URL = "..."
# MAX_RETRY = 3


## 文档字符串
def greet(name):
    """向用户打招呼（模块/函数文档用 docstring）"""
    return f"Hello, {name}"


def create_user(name: str, age: int) -> dict:
    """
    docstring
    创建用户记录
    Args:
        name: 用户名
        age: 年龄
    Returns:
        包含id,name,age的字典
    """
    return {id: 1, "name": name, "age": age}
