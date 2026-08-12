import os
from pathlib import Path
from dotenv import load_dotenv

# 获取项目的根目录的绝对路径
BASE_DIR = Path(__file__).resolve().parent.parent

# 从根目录下面加载.env文件，override=True表示如果覆盖已经存在的环境变量
load_dotenv(BASE_DIR / ".env", override = True )

class Config:
    # 项目根目录
    BASE_DIR = BASE_DIR
    # 模板的根目录
    TEMPLATE_DIR = BASE_DIR / "templates"
    # 静态文件根目录
    STATIC_DIR = BASE_DIR / "static" 
    # 应用密钥
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    # 数据库地址,变量名固定不能修改 -------------------   ******** -----------------
    SQLALCHEMY_DATABASE_URI = os.getenv( # 获取。env文件中的地址
        "DATABASE_URL", "mysql+pymysql://root:root@127.0.0.1:3306/job"
    )
    # 是否跟踪数据库的修改
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # 是否开启调试模式
    FLASK_DEBUG = os.getenv("FLASK_DEBUG", "1") == "1"
    # 主机
    FLASK_HOST = os.getenv("FLASK_HOST", "127.0.0.1")
    # 端口号
    FLASK_PORT = os.getenv("FLASK_PORT", "5000")
    # 最大的JD长度
    MAX_JD_LENGTH = int(os.getenv("MAX_JD_LENGTH", "10000"))
    # 简历最大字符数
    MAX_AI_RESUME_CHARS = int(os.getenv("MAX_AI_RESUME_CHARS", "12000"))
    DEEPSEEK_API_KEY = os.getenv(
        "DEEPSEEK_API_KEY", "sk-***********"
    )
    DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
    DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-v4-pro")