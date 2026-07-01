from flask import Blueprint, render_template, request, redirect, url_for

# 创建一个用户认证的蓝图
# 第一个参数auth是蓝图的名称
# 第二个参数__name__用于确定蓝图的根路径
# url_prefix="/auth" 表示所有的路由都会自动添加/auth前缀
auth_bp = Blueprint("authyyy", __name__, url_prefix="/auth")
# 蓝图的名字和它所在的模块名之间没有关系


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        email = request.form.get("email", "")
        if not username or not email or not password:
            error = "请填写所有的字段"
            return render_template("auth/register.html", error=error)
        return f"<h1>用户注册成功</h1><p>用户名:{username}</p><a href='/auth/login'>去登录</a>"
    else:
        return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == "admin" and password == "123456":
            return redirect(url_for("index"))
        else:
            error = "用户名或密码错误"
            return render_template("auth/login.html", error=error)
    else:
        return render_template("auth/login.html")
