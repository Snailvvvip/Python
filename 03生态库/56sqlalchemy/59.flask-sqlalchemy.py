from flask import Flask, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column


class Base(DeclarativeBase):
    pass


# 创建扩展对象，指定model_class以支持Mapped类型注解
db = SQLAlchemy(model_class=Base)


# 定义 User 模型，继承 db.Model
class User(db.Model):
    # 指定映射的数据库表名
    __tablename__ = "users"
    # 主键列
    id: Mapped[int] = mapped_column(primary_key=True)
    # 列字段定义
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    # 年龄
    age: Mapped[int] = mapped_column()

    # 定义对象的字符串表示，便于调试输出
    def __repr__(self):
        # 返回格式化字符串
        return f"<User(id={self.id}, name='{self.name}', age={self.age})>"


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "mysql+pymysql://root:root@127.0.0.1:3306/aidb?charset=utf8mb4"
)
# 让数据库绑定flask应用 建立数据库连接
db.init_app(app)


# 查询用户列表
@app.route("/users")
def user_list():
    users = db.session.scalars(db.select(User).order_by(User.id)).all()
    return {"users": [user.name for user in users]}


# 添加用户
@app.route("/users", methods=["POST"])
def user_create():
    user = User(name=request.form["name"], age=int(request.form["age"]))
    db.session.add(user)
    db.session.commit()
    return redirect(url_for("user_detail", id=user.id))


# 查看单个用户
@app.route("/users/<int:id>", methods=["GET"])
def user_detail(id):
    user = db.session.get(User, id)
    return {"id": user.id, "name": user.name, "age": user.age}


# 更新用户
@app.route("/users/<int:id>", methods=["PUT"])
def user_update(id):
    user = db.get_or_404(User, id)
    user.name = request.form.get("name", user.name)
    user.age = request.form.get("age", user.age)
    db.session.commit()
    return {"ok": True}


# 删除用户
@app.route("/users/<int:id>", methods=["DELETE"])
def user_delete(id):
    user = db.get_or_404(User, id)
    db.session.delete(user)
    db.session.commit()
    return {"ok": True}


# 按条件查唯一一条，找不到则返回 404
@app.route("/users/by-name/<name>")
def user_by_name(name):
    # one_or_404 接收 select 语句
    user = db.one_or_404(db.select(User).filter_by(name=name))
    return {"name": user.name}


# 分页：从 URL 参数 ?page=1&per_page=10 读取页码
@app.route("/users/page")
def user_page():
    # paginate 返回 Pagination 对象
    page = db.paginate(db.select(User).order_by(User.id))
    # page.items 为当前页数据，page.pages 为总页数
    return {
        "page": page.page,
        "pages": page.pages,
        "users": [u.name for u in page.items],
    }


# 基于绑定后的配置创建表
with app.app_context():
    db.create_all()
# 顺序是必须先init_app,建立和数据库的连接后才可以create_all创建表

app.run(debug=True)


# db.init_app(app)
# 1.读取app.config 获取SQLALCHEMY_DATABASE_URI数据库连接配置
# 2.创建引擎db.engine 建立数据库连接池
# 3.绑定到当前的应用 ，让flask应用和sqlalchemy关联起来
# 4.创建db.session 初始化会话管理器

##  db.create_all()
# 1.读取db.Model 获取所有继承自db.Model的模型类
# 2.获取引擎 db.engine,db.engine是由init_app创建的
# 3.执行建表SQL， 创建表
# 所以 db.create_all()必须 在app.app_context():中运行，因为要访问应用信息与配置
