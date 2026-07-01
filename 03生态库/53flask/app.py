from flask import Flask, render_template
from bbb.authxxx import auth_bp
from bbb.blog import blog_bp
from bbb.api import api_bp

app = Flask(__name__)
# 注册用户认证蓝图
app.register_blueprint(auth_bp)
app.register_blueprint(blog_bp)  # 注册博客Blueprint
app.register_blueprint(api_bp)  # 注册API Blueprint


@app.route("/")
def index():
    return render_template("index.html")


app.run(debug=True)
