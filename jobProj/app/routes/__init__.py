from app.routes.health import health_bp
from app.routes.resume import resume_bp
from app.routes.jd import jd_bp
from app.routes.analyze import analyze_bp
from app.routes.report import report_bp


def register_blueprints(app):
    app.register_blueprint(health_bp)
    app.register_blueprint(resume_bp)
    app.register_blueprint(jd_bp)
    app.register_blueprint(analyze_bp)
    app.register_blueprint(report_bp)
