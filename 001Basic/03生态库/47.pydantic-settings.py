"""

# 会从环境变量中或.env文件中加载
class Settings(BaseSettings):
    app_name: str = "MyApp"
    debug: bool = True
    database_url: str = "sqllite:///./local.db"
    # model_config是固定名称吗？ 是的
    model_config = {
        "env_file": ".env",  # 指定.env文件的路径
        "env_file_encoding": "utf-8",  # 指定.env文件编码格式
        "case_sensitive": False,  # 环境变量名是否不区分大小写
    }


# 优先级  环境变量> .env文件>默认值

settings = Settings()
print(settings.app_name)
print(settings.debug)
print(settings.database_url)


from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    username: str = "默认值第四优先级"
    model_config = SettingsConfigDict(
        env_prefix="MYAPP_",
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings = Settings()
print(settings.username)


from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    api_key: str = Field(default="", validation_alias="MY_SECRET_KEY")


settings = Settings()
print(settings.api_key)


from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseConfig(BaseModel):
    host: str = "localhost"
    port: int = 5432


class Settings(BaseSettings):
    db: DatabaseConfig = DatabaseConfig()
    app_name: str = "MyApp"
    model_config = SettingsConfigDict(env_nested_delimiter="__")


settings = Settings()
print(settings)
print(settings.db.host)
print(settings.db.port)
"""

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "MyApp"
    debug: bool = False
    port: int = 8000
    # cli_parse_args=True的意思是开启CLI解析
    model_config = SettingsConfigDict(cli_parse_args=True)


settings = Settings()
# python 47.pydantic-settings.py --app_name "我的应用" --debug true --port 9000
print(
    settings.app_name,
    settings.debug,
    settings.port,
)
