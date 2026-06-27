"""
from pathlib import Path

# 用/拼接路径，可以实现跨平台的兼容，这里的/不是路径分隔符，而是操作符或者说运算符
p = Path("data") / "logs" / "app.log"
# 转成绝对路径并规范化
abs_p = p.resolve()
print(abs_p)
print(__file__)
# 获取当前脚本所在的目录
base = Path(__file__).resolve().parent
print(base)
config = base / "config" / "settings.json"
print(config)



# 示例：manage.py 在项目根时
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent
# 拼接 .env 文件路径
env_file = BASE_DIR / ".env"
print(env_file)



from pathlib import Path

path = Path("data/log/app.log")
# 包含扩展名的文件名
print(path.name)
# 不包含扩展名的文件名
print(path.stem)
# 扩展名
print(path.suffix)
# 父目录
print(path.parent, path.parent.parent, path.parent.parent.parent)
# 判断文件是否存在
print(path.exists())
# 判断是否是文件
print(path.is_file())
# 判断是否是目录
print(path.is_dir())


from pathlib import Path

# 拼接日志目录路径
log_dir = Path("logs") / "2025"
# 创建log_dir目录，如果它的父目录不存在的，也会级联创建父目录，如果目录已经存在，也不报错
log_dir.mkdir(parents=True, exist_ok=True)
# 匹配当前目录下所有的.py文件
for py in Path(".").glob("*.py"):
    print(py)
# 递归搜索当前src目录以及其子目录下面的所有的py文件
for py in Path(".").rglob("*.py"):
    print(py)




# 导入 os 模块
import os

# 拼接路径
full = os.path.join("data", "uploads", "a.png")
print(full)
# 路径是否存在
print(os.path.exists(full))
# 是否为文件
print(os.path.isfile(full))
# 是否为目录
print(os.path.isdir("data"))
# 取文件名
print(os.path.basename(full))
# 取目录部分
print(os.path.dirname(full))


from pathlib import Path

# 创建 Path 对象
path = Path("config.json")
# 读取文本内容
text = path.read_text(encoding="utf-8")
# 写入 JSON 文本
path.write_text('{"ok": true}', encoding="utf-8")
# 或交给 open 读写
with open(path, "r", encoding="utf-8") as f:
    data = f.read()
    print(data)


from pathlib import Path

# 配置/静态资源路径（假设当前文件在static子目录，parent.parent 回到项目根）
BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_DIR = BASE_DIR / "templates"
# 启动前确保上传目录存在
(BASE_DIR / "media" / "uploads").mkdir(parents=True, exist_ok=True)
# 按扩展名收集导出文件
csv_files = list((BASE_DIR / "exports").glob("*.csv"))
print(csv_files)


# 根目录的上级目录都找得到吗

from pathlib import Path

path = Path("data").resolve()
print(path)
print(path.parent)
print(path.parent.parent)
print(path.parent.parent.parent)
print(path.parent.parent.parent.parent)
print(path.parent.parent.parent.parent.parent)


# __file__ 是cwd 目录吗 不是的
# D:\projects\python_system\1.python\26.path.py
# __file__是当前的脚本所在的绝对路径，和CWD无关
from pathlib import Path
import os

print(os.getcwd())  # 可能会变，不同的目录下执行这个脚本，cwd可能有会变
path = Path(__file__).resolve()  # 但是__file_永远不会变的
print(path)
"""

from pathlib import Path
import os

path = Path("my_folder")
# 777    7 4+2+1 4=读 2 写 1 执行
# 0o755 = d rwx r-x  r-x   d目录 所有的者是读写执行权限 所在组有读和执行权限，不能写 其它人也是读和执行权限，不能写
path.mkdir(mode=0o755, exist_ok=True)
