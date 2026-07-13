from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


app = Flask(__name__)
# 指定MYSQL的地址
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "mysql+pymysql://root:root@127.0.0.1:3306/aidb?charset=utf8mb4"
)
# 创建扩展对象，指定model_class以支持Mapped类型注解
db = SQLAlchemy(app, model_class=Base)
# 进入应用上下文中
with app.app_context():
    # 根据db.Model子类创建表
    db.create_all()
