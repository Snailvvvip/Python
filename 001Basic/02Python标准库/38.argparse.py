"""
import sys

print(sys.argv)
if len(sys.argv) < 2:
    print("错误，请提供文件名")
    sys.exit(1)
filename = sys.argv[1]
print(f"处理文件:{filename}")



import argparse

# 创建参数解析器并设置描述
parser = argparse.ArgumentParser(description="文件处理工具")
# 添加必需的位置参数 filename
parser.add_argument("filename", help="要处理的文件名")
# 解析命令行参数
args = parser.parse_args()
# 通过args对象访问解析的结果
print(args)
print(f"处理文件:{args.filename}")


# 导入 argparse
import argparse

# 创建文件复制工具的解析器
parser = argparse.ArgumentParser(description="文件复制工具")
parser.add_argument("source", help="源文件路径")
# 38.argparse.py: error: the following arguments are required: dest
parser.add_argument("dest", help="目标文件路径")
args = parser.parse_args()
print(f"从{args.source}复制到{args.dest}")

# 导入 argparse
import argparse

# 创建解析器
parser = argparse.ArgumentParser(description="文件处理工具")
parser.add_argument("filename", help="要处理的文件名")
parser.add_argument("-v", "--verbose", action="store_true", help="显示详细输出")
parser.add_argument("-n", "--number", type=int, default=1, help="处理次数(默认为1)")
parser.add_argument("-n", "--number", type=int, default=1, help="处理次数(默认为1)")
args = parser.parse_args()
print(args)


# 导入 argparse
import argparse

# 创建解析器
parser = argparse.ArgumentParser(description="文件处理工具")
parser.add_argument("count", type=int, help="整数的统计数字")
parser.add_argument("-p", "--price", type=float, help="价格")
args = parser.parse_args()
print(args)


# 导入 argparse
import argparse

# 创建解析器
parser = argparse.ArgumentParser(description="文件处理工具")
parser.add_argument("-v", "--verbose", action="store_true", help="详细输出")
parser.add_argument("-d", "--debug", action="store_true", help="调试模式")
parser.add_argument("-n", "--no-cache", action="store_false", help="禁用缓存")
args = parser.parse_args()
print(args)
"""

# 导入 argparse
import argparse

# 创建解析器
parser = argparse.ArgumentParser(description="文件处理工具")
parser.add_argument("files", nargs="+", help="要处理的文件(至少一个)")
parser.add_argument("--mode", choices=["read", "write", "append"], default="read")
args = parser.parse_args()
print(args)
