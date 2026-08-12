from datetime import datetime, timezone
from app.extensions import db


class Resume(db.Model):
    __tablename__ = "resumes"
    # 简历表主键
    id = db.Column(db.Integer, primary_key=True)
    # 上传的简历的文件名
    filename = db.Column(db.String(256), nullable=False)
    # 简历的文本内容
    text_content = db.Column(db.Text, nullable=True)
    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    # 定义与Analysis模型的关系，反向引用名为resume
    analyses = db.relationship("Analysis", back_populates="resume")