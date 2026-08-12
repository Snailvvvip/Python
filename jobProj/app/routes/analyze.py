from flask import Blueprint, flash, redirect, render_template, request, session, url_for
import json
from app.extensions import db
from app.models import Analysis
from app.services.resume_parser import parse_resume
from app.routes.helpers import get_current_resume
from app.services.ai_analyzer import analyze_resume_jd

analyze_bp = Blueprint("analyze", __name__)


@analyze_bp.get("/analyze")
def waiting():
    # 获取当前的会话中的简历
    resume = get_current_resume()
    # 如果简历尚未上传，则提示跳转到简历上传页面 第一步
    if not resume:
        flash("请先上传简历", "error")
        return redirect(url_for("resume.upload"))
    # 获取会话中已经输入的JD文本，并去除首尾空格
    jd_text = session.get("jd_text", "").strip()
    if not jd_text:
        flash("请先输入JD", "error")
        return redirect(url_for("jd.input"))  # 第二步
    return render_template(
        "analyzing.html",
        resume=resume,
        jd_preview=jd_text[:120] + ("..." if len(jd_text) > 120 else ""),
        current_step=3,
    )


@analyze_bp.post("/analyze/run")
def run():
    # 获取当前的会话中的简历
    resume = get_current_resume()
    # 如果简历尚未上传，则提示跳转到简历上传页面 第一步
    if not resume:
        flash("请先上传简历", "error")
        return redirect(url_for("resume.upload"))
    # 获取会话中已经输入的JD文本，并去除首尾空格
    jd_text = session.get("jd_text", "").strip()
    if not jd_text:
        flash("请先输入JD", "error")
        return redirect(url_for("jd.input"))  # 第二步
    # 在这里调用AI分析服务并获取分析结果
    try:
        result = analyze_resume_jd(resume.text_content, jd_text)
    except ValueError as exc:
        flash(str(exc), "error")
        return redirect(url_for("analyze.waiting"))
    except Exception:
        flash("分析失败，请稍后重试", "error")
        return redirect(url_for("analyze.waiting"))

    analysis = Analysis(
        resume_id=resume.id,
        jd_text=jd_text,
        result=json.dumps(result, ensure_ascii=False),  # 把字典转成字符串
        score=result.get("score"),
        recommend_apply=result.get("recommend_apply"),
    )
    db.session.add(analysis)
    try:
        db.session.commit()
    except Exception as exc:
        print("分析结果保存失败", str(exc))
        db.session.rollback()
        flash("分析结果保存失败，请稍后重试", "error")
        return redirect(url_for("analyze.waiting"))

    print('analysis.id----------------------:', analysis.id)
    return redirect(url_for("report.show", analysis_id=analysis.id))
