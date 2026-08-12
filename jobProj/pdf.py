# -*- coding: utf-8 -*-
# 说明：导入 Path，用于处理文件路径
from pathlib import Path

# 说明：导入 FPDF，用于生成测试 PDF
from fpdf import FPDF

# 说明：导入 pdfplumber，用于读取 PDF
import pdfplumber

# 说明：定义 demo_output 目录路径
demo_dir = Path("demo_output")

# 说明：创建目录，已存在则不报错
demo_dir.mkdir(exist_ok=True)

# 说明：测试 PDF 文件路径
pdf_path = demo_dir / "verify_install.pdf"

# 说明：创建 FPDF 对象
pdf = FPDF()

# 说明：添加一页
pdf.add_page()

# 说明：设置字体为 Helvetica，14 号
pdf.set_font("Helvetica", size=14)

# 说明：写入一行文字
pdf.cell(text="pdfplumber install ok")

# 说明：保存 PDF 到文件
pdf.output(str(pdf_path))

# 说明：用 with 打开 PDF 并读取第一页文字
with pdfplumber.open(pdf_path) as doc:
    text = doc.pages[0].extract_text()

# 说明：打印 pdfplumber 版本号
print("pdfplumber 版本：", pdfplumber.__version__)

# 说明：打印读取到的文字
print("读取到的文字：", text)
