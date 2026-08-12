from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
    abort,
)
import json
from app.extensions import db
from app.models import Analysis
from app.services.resume_parser import parse_resume
from app.routes.helpers import get_current_resume

report_bp = Blueprint("report", __name__)
# 定义一个推荐标签的字典，将英文key映射为中文
RECOMMEND_LABELS = {
    "apply": "建议投递",
    "watch": "观望",
    "skip": "不建议",
}

# 定义一个推荐类别的字典，将英文key映射为css类名
RECOMMEND_CLASSES = {
    "apply": "recommend-apply",
    "watch": "recommend-watch",
    "skip": "recommend-skip",
}


# 定义一个用于根据分数返回分数等级字符串的辅助函数
def _score_tier(score: int | None) -> str:
    # 如果分数为None，则返回中等分数等级
    if score is None:
        return "score-mid"
    # 如果分数大于等于70，返回高分等级
    if score >= 70:
        return "score-high"
    # 如果分数大于等于50，返回中等分数等级
    if score >= 50:
        return "score-mid"
    # 否则返回低分等级
    return "score-low"


@report_bp.get("/report/<int:analysis_id>")
def show(analysis_id: int):
    analysis = db.session.get(Analysis, analysis_id)
    print(f"analysis_id--------------------:{analysis_id}")
    if not analysis or not analysis.result:
        abort(404)

    result = analysis.result
    recommend = analysis.recommend_apply
    score = analysis.score
    print(f"{analysis.id}-------{analysis.jd_text}----{result}---{score}----------{recommend}")
    return render_template(
        "report.html",
        analysis=analysis,
        result=json.loads(result),
        current_step=4,
        recommend_label=RECOMMEND_LABELS.get(recommend, "观望"),
        recommend_class=RECOMMEND_CLASSES.get(recommend, "recommend-watch"),
        score_tier=_score_tier(score),
    )
