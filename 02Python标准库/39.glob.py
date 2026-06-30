import glob

"""
files = glob.glob("*.txt")
print(files)


py_files = glob.glob("*.py")
print(py_files)

logs = glob.glob("logs/*.log")
print(logs)
# 分别查找.png和.jpg图片后合并成一成一个列表
images = glob.glob("*.png") + glob.glob("*.jpg")
print(images)


# 递归查找所有的子目录里的.py文件
all_py = glob.glob("**/*.py", recursive=True)
print(all_py)

# iglob返回迭代器，适合文件数据很多，需要要逐条处理的情况
for path in glob.iglob("**/*.py", recursive=True):
    print(path)


from pathlib import Path

p = Path(".")
for pyfile in p.rglob("*.py"):
    print(pyfile)
"""
# 导入 glob 模块
import glob

# 排序后遍历 data 目录下所有 .json 文件
for path in sorted(glob.glob("data/*.json")):
    # 以 UTF-8 编码打开每个匹配文件
    with open(path, encoding="utf-8") as f:
        print(f"读取: {path}")
        # 处理文件内容...


# 导入 glob 和 os 模块
import glob
import os

# 遍历 temp 目录下所有 .tmp 文件并删除
for path in glob.glob("temp/*.tmp"):
    os.remove(path)
    print(f"已删除: {path}")


# 导入 glob 模块
import glob

# 递归收集所有 .py 文件路径
py_files = glob.glob("**/*.py", recursive=True)
# 打印文件总数
print(f"共 {len(py_files)} 个 .py 文件")
# 预览前 5 个文件路径
for path in py_files[:5]:
    print(f"  {path}")
import logging

logger = logging.getLogger(__name__)
logger.info("打印日志")
