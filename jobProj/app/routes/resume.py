from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from app.extensions import db
from app.models import Resume
from app.services.resume_parser import parse_resume
from app.routes.helpers import get_current_resume

resume_bp = Blueprint("resume", __name__)


@resume_bp.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        # 从请求中获取上传的文件
        file = request.files.get("resume")
        # 读取文件的内容
        data = file.read()
        # 调用简历解析器获取文本内容
        text_content = parse_resume(file.filename, data)
        # 创建简历模型类的实例
        resume = Resume(filename=file.filename, text_content=text_content)
        # 将实例对象添加到数据库会话的
        db.session.add(resume)
        # 提交会话保存到数据库中
        db.session.commit()
        # 将当前刚刚上传的简历ID保存到会话中去
        session["resume_id"] = resume.id
        flash("简历上传成功", "success")
        return redirect(url_for("resume.upload"))

    return render_template("upload.html", current_step=1, resume=get_current_resume())
