from flask import Blueprint, jsonify
from sqlalchemy import text
from app.extensions import db

health_bp = Blueprint("health", __name__)
 
@health_bp.get("/api/health")
def health_check():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify({ "success": True, "database": 'ok' })
    except Exception as exc:
        return jsonify({ "success": False, "database": "error", "detail": str(exc) }), 503
