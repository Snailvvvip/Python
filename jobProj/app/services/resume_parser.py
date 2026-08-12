from pathlib import Path
import io
import pdfplumber
from docx  import Document

# 定义允许上传的简历文件的扩展名集合
ALLOWED_EXTENSIONS = {".pdf", ".docx"}
# 定义允许 上传的文件的最大大小，默认是10M
MAX_FILE_SIZE = 10 * 1024 * 1024


def parse_pdf(data: bytes) -> str:
    text_parts = []
    # 使用pdfplumber打开PDF文件
    with pdfplumber.open(io.BytesIO(data)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
    return "\n".join(text_parts).strip()

def parse_docx(data: bytes) -> str:
    doc = Document(io.BytesIO(data))
    text_parts = [para.text for para in doc.paragraphs if para.text.strip()]
    return "\n".join(text_parts).strip()

def validate_resume_file(filename: str, file_size: int):
    # 获取文件的扩展名并转小写
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("仅支持 PDF DOCX 格式")
    if file_size == 0:
        raise ValueError("文件为空，请选择有效文件")
    if file_size > MAX_FILE_SIZE:
        raise ValueError("文件大小不能超过10M")
def parse_resume(filename: str, data: bytes) -> str:
    validate_resume_file(filename, len(data))
    ext = Path(filename).suffix.lower()
    if ext == ".pdf":
        text = parse_pdf(data)
    else:
        text = parse_docx(data)
    if not text:
        raise ValueError("未能从简历文件中提取文本，请检查上传的文件内容")
    return text