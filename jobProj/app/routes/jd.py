from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from app.extensions import db
from app.models import Resume
from app.routes.helpers import get_current_resume
from app.config import Config
from app.services.jd_parser import parse_jd_url, validate_jd_text

jd_bp = Blueprint("jd", __name__)


@jd_bp.route("/jd", methods=["GET", "POST"])
def input():
    # 获取当前已经上传好的简历
    resume = get_current_resume()
    if not resume:
        flash("请先上传简历", "error")
        return redirect(url_for("resume.upload"))
    active_tab = "text"
    # 处理GET请求逻辑
    if request.method == "GET":
        active_tab = request.args.get("tab", "text")
        if active_tab not in ("text", "link"):
            active_tab = "text"
        # 从session中读取已经保存的岗位描述文本
        jd_text = session.get("jd_text", "")
        # 从session中读取已经保存的招聘网站的URL地址
        jd_url = session.get("jd_url", "")
    else:
        active_tab = "text"
        # 从session中读取已经保存的岗位描述文本
        jd_text = session.get("jd_text", "")
        # 从session中读取已经保存的招聘网站的URL地址
        jd_url = session.get("jd_url", "")
    if request.method == "POST":
        # 获取当前的动作类型 分析简历和JD用analyze，解析招聘网站的url地址是parse_url
        action = request.form.get("action", "analyze")
        # 如果是想解析JD链接
        if action == "parse_url":
            jd_url = request.form.get("jd_url", "").strip()
            session["jd_url"] = jd_url
            try:
                jd_text = parse_jd_url(jd_url)
                session["jd_text"] = jd_text
                flash("链接解析成功，已填入JD文本", "success")
                return redirect(url_for("jd.input", tab="text"))
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(url_for("jd.input", tab="link"))
        try:
            # 如果表单中有jd_text，取表单中的，如果表单中没有，就取会话中的
            if "jd_text" in request.form:
                source_text = request.form.get("jd_text", "")
            else:
                source_text = session.get("jd_text", "")
            # 校验并规范化JD文本内容
            jd_text = validate_jd_text(source_text)
            session["jd_text"] = jd_text
            return redirect(url_for("analyze.waiting"))
        except ValueError as exc:
            flash(str(exc), "error")
            jd_text = request.form.get("jd_text", session.get("jd_text", ""))
            active_tab = "text" if "jd_text" in request.form else "link"
    return render_template(
        "jd.html",
        resume=resume,
        current_step=2,
        jd_text=jd_text,
        jd_url=jd_url,
        active_tab=active_tab,
        max_jd_length=Config.MAX_JD_LENGTH,
    )
