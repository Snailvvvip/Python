from flask import (
    Flask,
    request,
    render_template,
    g,
    session,
    flash,
    redirect,
    url_for,
    get_flashed_messages,
    jsonify,
)

# 创建Flask应用实例  __name__用于确定应用的根路径，Flask会根据它找到模板文件和静态文件
# app = Flask(__name__)
"""
# 定义根路由
# @app.route("/")意思是当用户访问网站根目录/的时候会由index函数来进行响应
@app.route("/")
def index():
    return "<h1>首页</h1>"


@app.route("/about")
def about():
    return "<h1>关于我们</h1>"


# 定义动态路由
# <name>是URL参数，会通过URL地址传过来，传递给函数
# 访问 /user/张三的时候，会把张三传递name参数
@app.route("/user/<name>")
def show_user(name):
    return f"<h1>你好：{name}</h1>"


# 定义带类型的动态路由
# <int:post_id>表示post_id必须是整数
# 当访问/post/123的时候，会把post_id=123传递给show_post函数
@app.route("/post/<int:post_id>")
def show_post(post_id):
    return f"<h1>文章：{post_id}</h1>"


@app.route("/form", methods=["GET", "POST"])
def handle_form():
    # 如果请求的方法是POST的话
    if request.method == "POST":
        # 可以从request.form中获取表单字典中的数据
        username = request.form.get("username", "")
        return f"<h1>收到表单的数据:{username}</h1>"
    else:  # 如果是GET请求返回表单页面
        return ""
        <form method="post">
            <label>用户名</label>
            <input type="text" name="username">
            <button type="submit">提交</button>
        </form>
        ""


@app.route("/login", methods=["GET", "POST"])
def handle_login():
    # 如果请求的方法是POST的话
    if request.method == "POST":
        # 可以从request.form中获取表单字典中的数据
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == "admin" and password == "12345":
            return f"登录成功: 欢迎{username}"
        else:
            return f"登录失败，用户名或密码错误"
    else:  # 如果是GET请求返回表单页面
        return ""
        <form method="post">
            <label>用户名</label>
            <input type="text" name="username">
            <label>密码</label>
            <input type="password" name="password">
            <button type="submit">提交</button>
        </form>
        ""


# http://localhost:5000/search?q=444
# request.args={q:'444'}
@app.route("/search")
def search():
    query = request.args.get("q", "")
    if query:
        return f"搜索结果: 搜索关键字:{query}"
    else:
        return f"请输入搜索关键词"


# 启动开发服务器
# host=0.0.0.0. 表示监听所有的网络接口
# port=5000表示使用5000端口
# debug=True表示开启调试模式
# app.run(host="localhost", port=5000, debug=True)
# app.run(host="127.0.0.1", port=5000, debug=True)
# app.run(host="192.168.1.77", port=5000, debug=True)
app.run(host="0.0.0.0", port=5000, debug=True)

# g 对象是 Flask 提供的请求级别的全局变量，用于在同一个请求的多个函数之间共享数据。它在每个请求开始时创建，请求结束时自动清除。


def get_database_connection():
    return "db"


def get_user_posts(user_id):
    print(g.db)
    return ["post1", "post2"]


def get_user_comments(user_id):
    print(g.db)
    return ["comment1", "comment2"]


@app.route("/user/<user_id>")
def show_user(user_id):
    # 获取数据库连接
    g.db = get_database_connection()
    # 获取文章列表
    posts = get_user_posts(user_id)
    # 获取用户的评论列表
    comments = get_user_comments(user_id)
    return render_template("user.html", posts=posts, comments=comments)

import time


def get_current_user():
    return {"id": 1, "name": "张三", "role": "admin"}


def is_admin():
    return g.current_user.get("role") == "admin"


# 定义在请求开始前执行的函数
# before_request装饰器会在每个请求处理前执行
@app.before_request
def load_user():
    g.current_user = get_current_user()
    g.request_start_time = time.time()


@app.route("/")
def index():
    user_name = g.current_user["name"]
    is_admin_user = is_admin()
    return f""
     <h1>欢迎{user_name}</h1>
     <h1>管理员权限:{'是' if is_admin_user else '否'}<h1>
     <h2>请求的开始时间{g.request_start_time}</h2>
    ""


@app.route("/profile")
def profile():
    user = g.current_user
    return f""
        用户ID：{user["id"]}
        用户名：{user["name"]}
        角色:{user["role"]}
    ""


app.run()


import sqlite3

DATABASE = "example.db"


def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db


# 定义在请求开始前执行的函数
# before_request装饰器会在每个请求处理前执行
@app.before_request
def load_user():
    g._database = sqlite3.connect(DATABASE)


# 定义在请求结束时关闭数据库连接的函数
# @app.teardown_appcontext装饰器会在请求结束时执行
@app.teardown_appcontext
def close_db(error):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()


def get_user_by_id(user_id):
    db = get_db()
    cursor = db.execute("SELECT * FROM users WHERE id=?", (user_id,))
    user = cursor.fetchone()
    return dict(user) if user else None


@app.route("/user/<int:user_id>")
def show_user(user_id):
    user = get_user_by_id(user_id)
    if user:
        return f""
            ID:{user["id"]}
            姓名:{user["name"]}
            邮箱:{user["email"]}
        ""
    else:
        return "用户不存在"


app.run()


# g对象是全局的，若是两个不同的请求中都设置了g.db，且这是两个不一样的数据库连接，那么两个请求几乎同时进来时，后者的db会覆盖前者的db吗？
# 不会覆盖，关键是看g的对象的作用域
# g对象是请求作用域，不是真正的全局作用域，每个请求独立，不会互相干扰
# 当每个请求进来的时候，flask会创建独立的请求上下文，g对象会绑定在当前的请求上下文上，不同的请求的g是完全隔离的



# 定义路由，使用模板渲染
@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name)


@app.route("/users")
def show_users():
    users = ["张三", "李四", "王五"]
    return render_template("users.html", users=users)


app.run(debug=True)

from datetime import datetime


def format_date(date):
    return date.strftime("%Y年%m月%d日")


def get_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "早上好"
    elif hour < 18:
        return "下午好"
    else:
        return "晚上好"


# 定还要去context_processor函数
# 这个函数会在每次渲染模板的时候自动调用
# 返加的字典中的变量会注入到所有的模板上下文中
@app.context_processor
def inject_global_vars():
    return {
        "site_name": "我的网站",
        "site_url": "http://example.com",
        "current_year": 3000,
        "format_date": format_date,
        "greeting": get_greeting(),
    }


@app.route("/")
def index():
    return render_template("index.html", current_date=datetime.now())


@app.route("/about")
def about():
    return render_template("about.html")


app.run()


app.config["SECRET_KEY"] = "your-secret-key"

# 模拟用户数据（实际应用中来自数据库）
users = {
    "admin": {"name": "管理员", "email": "admin@example.com"},
    "user1": {"name": "用户1", "email": "user1@example.com"},
}


def get_current_user():
    ""获取当前登录用户""
    # 从session中获取用户名
    username = session.get("username")
    if username and username in users:
        return users[username]
    return None


# 将当前用户注入到所有模板
@app.context_processor
def inject_user():
    return {"current_user": get_current_user()}  # 每次渲染模板时都会获取最新用户信息


# 登录路由
@app.route("/login/<username>")
def login(username):
    if username in users:
        session["username"] = username
        return f'<h1>登录成功！</h1><p>欢迎，{users[username]["name"]}</p><a href="/">返回首页</a>'
    return "<h1>用户不存在</h1>"


# 登出路由
@app.route("/logout")
def logout():
    session.pop("username", None)
    return '<h1>已登出2</h1><a href="/">返回首页</a>'


# 首页路由
@app.route("/")
def index():
    # current_user已经在模板上下文中，不需要传递
    return render_template("index.html", current_user="新current_user")


# 运行应用
if __name__ == "__main__":
    app.run(debug=True)

app.config["SECRET_KEY"] = "your-secret-key"

users = {"admin": "123456", "user1": "password"}


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        # 如果用户输入的用户名和密码正确
        if username in users and users[username] == password:
            # 如果登录成功，则存储用户信息到session中
            session["username"] = username
            # 使用flash()存储成功的消息
            # 第1个参数是消息内容，第2个参数是消息类别(类别)
            # 其实flash的内部也是把消息放在了session里，因为只有会话才可以跨请求保存数据
            # flash消息特点是只能取一次，取完就销毁。这个消息只能显示一次，
            flash("登录成功，欢迎回来", "success")
            # 返回一个重定向到首页 url_for返回index对应的路由路径，用于指定重定向的路径
            return redirect(url_for("index"))
        else:
            flash("登录失败，用户名或密码错误，请重试", "error")
            return redirect(url_for("login"))
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("username", None)
    flash("你已经成功退出", "info")
    return redirect(url_for("index"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/test")
def test():
    return render_template("test.html", message="msg")


app.run()

# 不在标签内使用变量  是不是 {% message %} 就可以  {{ message }}是标签内使用变量

# 1.直接设置配置项
# app.config是一个字典，可以像普通字典一样操作
app.config["DEBUG"] = True
app.config["SECRET_KEY"] = "your-secret-key-here"
app.config["DATABASE_URL"] = "sqlite://mydatabase.db"
# 2.批量配置
app.config.update(
    DEBUG=True, SECRET_KEY="your-secret-key-here", DATABASE_URL="sqlite://mydatabase.db"
)
# print(app.config)
# 3. 从环境变量中读取
import os

app.config["DEBUG"] = os.getenv("DEBUG", "False") == "True"
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "your-secret-key-here")
app.config["DATABASE_URL"] = os.getenv("DATABASE_URL", "sqlite://mydatabase.db")


## 4.使用配置类 这个才是最推荐的方式 使用配置类更清晰，更容易管理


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



# config.py
class DevelopmentConfig:
    DEBUG = True
    SECRET_KEY = "dev-key"


# app.py
from flask import Flask

app = Flask(__name__)

# 使用字符串路径加载配置
# 格式: '模块路径.类名'
app.config.from_object("config.DevelopmentConfig")

# 验证配置
print(app.config["DEBUG"])  # 输出: True



# 模拟用户数据（实际应用中来自数据库）
users = [
    {"id": 1, "name": "张三", "email": "zhangsan@example.com"},
    {"id": 2, "name": "李四", "email": "lisi@example.com"},
    {"id": 3, "name": "王五", "email": "wangwu@example.com"},
]


# 定义获取所有用户的API
# 返回JSON格式的数据
@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify(users)


# 返回单个用户的详情
@app.route("/api/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    # 根据ID查找对应的用户
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return jsonify({"error": "用户未找到"}), 404
    return jsonify(user)


@app.route("/api/users", methods=["POST"])
def create_user():
    from flask import request

    # request.json获取请求体中的JSOn数据
    data = request.json
    # 如果没有请求体 或者请求体里没有name字段 或者请求体里没有email
    if (not data) or ("name" not in data) or ("email" not in data):
        return jsonify({"error": "缺少必填字段"}), 400
    new_user = {"id": len(users) + 1, "name": data["name"], "email": data["email"]}
    users.append(new_user)
    return jsonify(new_user), 201


app.run()
"""

app = Flask(__name__, template_folder="my_templates", static_folder="my_static")


@app.route("/")
def index():
    return render_template("static.html")


app.run()
