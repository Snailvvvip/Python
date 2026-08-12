from flask import session
from app.extensions import db
from app.models import Resume


def get_current_resume():
    resume_id = session.get("resume_id")
    if not resume_id:
        return None
    resume = db.session.get(Resume, resume_id)
    if not resume:
        session.pop("resume_id", None)
    return resume
