"""
import os
from dotenv import load_dotenv
from pathlib import Path

# load_dotenv会自动查找当前目录下面的.env文件
# 1. 加载当前目录下面.env.local文件
load_dotenv(".env.local")
# 2. 还可以指定绝对路径
load_dotenv("D:/projects/python_system/1.python/.env")
# 3.可以Path对象
env_path = Path(".") / ".env"
load_dotenv(dotenv_path=env_path)
# 3. 配置项
load_dotenv(
    dotenv_path=env_path,  # 指定.env文件的路径，默认就是 .env
    verbose=True,  # 显示加载信息 默认是False
    override=False,  # 是否覆盖已经存在的环境变量，默认是False
    interpolate=True,  # 是否进行变量插件，默认是True
    encoding="utf-8",  # 指定文件的编码
)
api_key = os.getenv("API_KEY")
print(api_key)


# 导入必要的模块
from dotenv import dotenv_values

config = dotenv_values(".env")
print(config)



# 导入必要的模块
import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()


# 定义配置验证器
class ConfigValidator:
    # 定义必要的配置项
    REQUIRED_KEYS = ["SECRET_KEY", "DATABASE_URL", "API_KEY"]

    @classmethod
    def validate(cls):
        # 存储缺失的配置项
        missing = []

        # 检查每个必要的配置项
        for key in cls.REQUIRED_KEYS:
            # 如果配置项不存在或为空，添加到缺失列表
            if not os.getenv(key):
                missing.append(key)

        # 如果有缺失的配置项，抛出异常
        if missing:
            raise ValueError(f"缺少必要的环境变量: {', '.join(missing)}")

        # 所有配置都存在
        print("✓ 所有必要配置已设置")


# 在应用启动时验证配置
try:
    ConfigValidator.validate()
    print("应用可以正常启动")
except ValueError as e:
    print(f"配置错误：{e}")
    print("请检查 .env 文件，确保所有必要的配置都已设置")
"""

# from dotenv import load_dotenv

import os
from pathlib import Path


# 加载 .env 文件
def load_dotenv(dotenv_path: str = ".env", encoding: str = "utf-8"):
    """
    加载.env文件中的环境变量
    规则
    1  格式  KEY=VALUE
    2. #开头的行是注释，可以忽略
    3. 空行可以忽略
    4. 已经存在的环境变量不会被覆盖
    """
    env_file = Path(dotenv_path)
    if not env_file.is_absolute():
        env_file = Path.cwd() / dotenv_path
    if not env_file.exists():
        return False
    with open(env_file, "r", encoding=encoding) as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            # 跳过空行和注释
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            equal_index = line.index("=")
            key = line[:equal_index].strip()
            value = line[equal_index + 1 :].strip()
            # 去除引号
            if len(value) >= 2:
                if (value.startswith('"') and value.endswith('"')) or (
                    value.startswith("'") and value.endswith("'")
                ):
                    value = value[1:-1]
            if key not in os.environ:
                os.environ[key] = value
    return True


load_dotenv(".env")
print(os.environ)
