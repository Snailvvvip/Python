# 静态文件

- 默认模版文件放在templates文件夹中，可以通过template_folder制定文件位置（app = Flask(__name__, template_folder='my_templates')）
- 默认静态资源放在static文件夹中，可以通过template_folder制定文件位置（app = Flask(__name__, static_folder='my_static')）


# g 对象（全局变量）
g 对象是 Flask 提供的请求级别的全局变量，用于在同一个请求的多个函数之间共享数据。它在每个请求开始时创建，请求结束时自动清除。
## 问题场景：
- 在视图函数中需要调用多个辅助函数
- 这些辅助函数都需要访问相同的数据（如当前用户、数据库连接等）
- 如果每次都通过参数传递会很繁琐
## 特点
- 请求级别：g 对象只在同一个请求中有效，不同请求之间的 g 对象是独立的
- 自动清除：每个请求结束后，g 对象会自动清除，不需要手动清理
- 线程安全：Flask 确保每个请求的 g 对象是线程安全的
- 属性访问：访问不存在的属性会抛出 AttributeError，建议使用 getattr(g, 'key', default) 或先检查

## 使用场景：
- 使用 before_request：在 @app.before_request 中初始化 g 对象的数据
- 使用 teardown_appcontext：在 @app.teardown_appcontext 中清理资源（如关闭数据库连接）
- 避免存储大量数据：g 对象应该只存储请求级别需要的小量数据
- 使用辅助函数：通过辅助函数访问 g 对象，而不是直接访问，提高代码可维护性

# context_processor
```python
# 定义context_processor函数
# 这个函数会在每次渲染模板时自动调用
# 返回的字典中的变量会被注入到所有模板的上下文中
@app.context_processor
def inject_global_vars():
    # 返回一个字典，字典中的键值对会成为模板中的全局变量
    return {
        'site_name': '我的Flask网站',
        'site_url': 'https://example.com',
        'current_year': 3000
    }
```
# Flash Messages（闪存消息）
Flash Messages 是 Flask 提供的在请求之间传递消息的机制。它通常用于在操作完成后（如登录成功、数据保存成功）向用户显示提示信息。

## 问题场景：

用户提交表单后，需要重定向到另一个页面
重定向后，原来的页面数据已经丢失
需要在新的页面上显示操作结果（成功或失败）


# app.config.from_object()
app.config.from_object() 是Flask提供的从对象（类或模块）加载配置的方法。
```python
app.config.from_object(obj)
# 参数：
# obj：配置对象，可以是：
# 1. 配置类（推荐）
# 2. Python模块（包含配置变量的模块）
# 3. 配置对象的字符串路径（如 'config.DevelopmentConfig'
```

## 原理
- from_object() 会遍历对象的所有属性
- 只加载大写的属性作为配置项
- 忽略私有属性（以下划线开头的属性）
- 忽略方法和特殊属性

# app.config
## 配置方式
1. 直接设置配置项
- app.config是一个字典，可以像普通字典一样操作
```python
app.config["DEBUG"] = True
app.config["SECRET_KEY"] = "your-secret-key-here"
print(app.config)

```
2. 批量配置
```python
app.config.update(
    DEBUG=True, SECRET_KEY="your-secret-key-here", DATABASE_URL="sqlite://mydatabase.db"
)
```
3. 从环境变量中读取
```python
import os

app.config["DEBUG"] = os.getenv("DEBUG", "False") == "True"
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "your-secret-key-here")
app.config["DATABASE_URL"] = os.getenv("DATABASE_URL", "sqlite://mydatabase.db")
```
4. 使用配置类 (这个是最推荐的方式 )
- 使用配置类更清晰，更容易管理 
```python
import os
from config import config

app = Flask(__name__)
# 从环境变量中获取配置环境名称 ，默认为development
config_name = os.getenv("FLASK_ENV", "development")
# 使用from_object方法来加载配置类
# from_object会加载配置类中所有的大写的属性作为配置项
app.config.from_object(config[config_name])
print(f"当前的环境:{config_name}")
print(f"DEBUG:{app.config['DEBUG']}")
print(f"DATABASE_URL:{app.config['DATABASE_URL']}")
 
```
## Flask配置的加载顺序（优先级从高到低）：

- 直接设置：app.config['KEY'] = 'value'（最高优先级）
- from_object()：app.config.from_object(Config)
- from_envvar()：从环境变量指定的文件加载
- from_pyfile()：从Python文件加载
- 默认值：Flask内置的默认配置（最低优先级）




 