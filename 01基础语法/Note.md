# __name__
系统自动生成的内置变量，用来记录当前模块（也就是 .py 文件）的名字；__name__的值取决于模块如何执行：直接运行当前文件时的值："__main__"，被其他文件导入时的值：模块的名称（文件名，不含 .py）。

# with
with 语句用于自动管理资源：进入时做准备工作，退出时（无论正常还是异常）做清理工作。

## 最常见的应用场景

- 文件读写
- 多线程中的锁（Lock）
- 数据库连接
- 网络请求（如 requests 库）
- 同时管理多个资源：同时打开两个文件（比如一个用来读，一个用来写），不需要写两层嵌套的 with，用逗号隔开就可以了,如下：
```python
# 同时管理多个资源
with open('input.txt', 'r') as f1, open('output.txt', 'w') as f2:
    data = f1.read()
    f2.write(data.upper())
# 两个文件都会在结束后被自动关闭
```
## contextlib 标准库
- contextlib 是 Python 标准库，用于简化上下文管理器的编写，无需手写 __enter__ 和 __exit__。
- 项目中最常用的是 @contextmanager 装饰器，用生成器函数快速定义进入/退出逻辑。
- 用 @contextmanager 装饰一个生成器函数，yield 之前的代码是进入逻辑，yield 之后是退出逻辑。
- yield 后面的值会传给 with ... as 变量，没有值时写 yield 即可。
- 清理代码必须放在 try/finally 中，确保 with 块内发生异常时也会执行。
- 生成器里只能 yield 一次，这是 @contextmanager 与普通生成器的核心区别。

# __init__.py
包标识符，包含 __init__.py 文件的文件夹会被解释器视为一个包允许被导入。

## 1. 执行包的初始化代码
当你第一次导入一个包时，__init__.py 里的代码会被自动执行。可以在这里做一些全局的初始化工作，比如：
- 设置包的版本号（__version__ = "1.0.0"）
- 初始化日志配置
- 检查环境变量或依赖

## 2. 控制 import * 的行为（__all__ 变量）
当使用 from my_package import * 时，Python 默认会导入包里所有不以下划线开头的模块。但如果想精确控制哪些东西能被“一把梭”导入，可以在 __init__.py 里定义 __all__ 列表：
```python
# my_package/__init__.py
__all__ = ["module_a", "module_b"] 
# 这样 import * 时，只会导入这两个模块，其他的会被忽略
```
## 3. 简化导入路径（暴露核心接口）
例如，用户需要写很长的导入路径：from my_package.sub_module.complex_class import MyClass。
但你可以在 my_package/__init__.py 中提前把它“提”上来：
```python
# my_package/__init__.py
from .sub_module.complex_class import MyClass
```
使用时就可以直接写：from my_package import MyClass。像 requests、pandas 这些知名库，都是利用这个机制让用户的导入代码变得非常简洁的。