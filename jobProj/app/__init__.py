
from flask import Flask
from app.config import Config
from app.extensions import db
from app.routes import register_blueprints 

# 从datetime模块导入timezone类，用于处理时区信息
from datetime import timezone

# 从zoneinfo模块导入ZoneInfo类，用于指定具体的时区
from zoneinfo import ZoneInfo

LOCAL_TZ = ZoneInfo("Asia/Shanghai")

def create_app(config_class=Config):
    # 创建Flask应用实例app，并指定模板和静态文件目录
    app = Flask(
        __name__,
        template_folder=config_class.TEMPLATE_DIR,
        static_folder=config_class.STATIC_DIR,
        )
    # 从配置类中加载配置信息，如数据库地址等  --------------------------- ********** -----------------
    app.config.from_object(config_class) 
    # 初始化APP，将app绑定到db上
    db.init_app(app)

    # 定义一个模板过滤器，名称为"localtime"
    @app.template_filter("localtime")
    # 定义一个用于格式化本地时间的函数，接受时间dt和格式fmt参数，fmt默认值为"%Y-%m-%d %H:%M"
    def format_localtime(dt, fmt="%Y-%m-%d %H:%M"):
        # 如果dt为None或False，直接返回空字符串
        if not dt:
            return ""
        # 将传入的dt对象的时区设置为UTC时间
        utc_dt = dt.replace(tzinfo=timezone.utc)
        # 将UTC时间转换为上海本地时区，并按照指定格式输出字符串
        return utc_dt.astimezone(LOCAL_TZ).strftime(fmt)
    
    # 注册蓝图到App，也就是注册路由
    register_blueprints(app)
    # 在应用的上下文中创建所有的数据表
    with app.app_context():
        db.create_all()
    return app