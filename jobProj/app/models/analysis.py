from datetime import datetime, timezone
from app.extensions import db


class Analysis(db.Model):
    __tablename__ = "analyses"
    # 分析结果表主键
    id = db.Column(db.Integer, primary_key=True)
    # 岗位描述的文本内容, nullable=True表示该字段可以为空
    jd_text = db.Column(db.Text, nullable=True)
    # 分析结果
    result = db.Column(db.Text, nullable=True)
    # 匹配的分数
    score = db.Column(db.Integer, nullable=True)
    # 定义是否推荐投递结果
    recommend_apply = db.Column(db.String(16), nullable=True)
    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    # 定义此表的外键,简历ID，关联到resumes简历表的主键ID
    resume_id = db.Column(db.Integer, db.ForeignKey("resumes.id"), nullable=False)
    # 定义与Resume模型的关系，允许反向查找所有的analyses
    resume = db.relationship("Resume", back_populates="analyses")
