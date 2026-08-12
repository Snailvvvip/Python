# config.py
import os


# 基础配置类
class Config:
    # 从环境变量读取，如果没有则使用默认值
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")

    # 数据库配置
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI", "sqlite:///app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # 其他配置
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB


# 开发环境配置
class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.getenv("DEV_DATABASE_URI", "sqlite:///dev.db")


# 生产环境配置
class ProductionConfig(Config):
    DEBUG = False
    # 生产环境应该从环境变量读取敏感信息
    SECRET_KEY = os.getenv("SECRET_KEY")  # 必须设置，不能有默认值
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI")  # 必须设置


# 测试环境配置
class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"  # 内存数据库，测试后自动删除


# 配置字典
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}
