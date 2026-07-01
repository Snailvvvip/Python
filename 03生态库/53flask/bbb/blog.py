# 导入Blueprint类和render_template函数
from flask import Blueprint, render_template

# 创建博客Blueprint
# url_prefix='/blog'表示所有路由都会添加'/blog'前缀
blog_bp = Blueprint(
    "blog", __name__, url_prefix="/blog", template_folder="blog_templates"
)

# 模拟博客文章数据
# 在实际应用中，这些数据来自数据库
posts = [
    {
        "id": 1,
        "title": "第一篇文章",
        "content": "这是我的第一篇博客文章内容。",
        "author": "小明",
        "date": "2024-01-01",
    },
    {
        "id": 2,
        "title": "学习Flask",
        "content": "今天学习了Flask的Blueprint，非常有用！",
        "author": "小红",
        "date": "2024-01-02",
    },
]


# 定义博客列表路由
# 实际URL是 /blog/
@blog_bp.route("/")
def list_posts():
    # 渲染博客列表模板
    return render_template("list.html", posts=posts)


# 定义文章详情路由
# 实际URL是 /blog/<post_id>
@blog_bp.route("/<int:post_id>")
def show_post(post_id):
    # 根据ID查找文章
    post = next((p for p in posts if p["id"] == post_id), None)

    # 如果文章不存在，返回404
    if post is None:
        return "<h1>文章未找到</h1>", 404

    # 渲染文章详情模板
    return render_template("detail.html", post=post)


# url_for('auth.register')
# # 'auth.register'表示auth Blueprint中的register函数对应的路径 /auth/register
