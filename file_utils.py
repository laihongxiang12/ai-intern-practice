from pathlib import Path

from pypdf import PdfReader
from docx import Document


def validate_file_path(path: Path) -> str | None:
    if not path.exists():
        return "错误：文件不存在"

    if not path.is_file():
        return "错误：这不是一个文件"

    return None


def get_file_info(path: Path) -> dict:
    return {
        "name": path.name,
        "suffix": path.suffix.lower(),
        "size": path.stat().st_size,
    }


def read_text_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return "错误：文件不存在"
    except PermissionError:
        return "错误：没有权限读取这个文件"
    except UnicodeDecodeError:
        return "错误：文件不是 UTF-8 编码，暂时无法读取"


def read_pdf(path: Path) -> str:
    try:
        reader = PdfReader(str(path))
        texts = []

        for page in reader.pages:
            text = page.extract_text()
            if text:
                texts.append(text)

        if len(texts) == 0:
            return "错误：未能从 PDF 中提取到文本，可能是扫描版 PDF"

        return "\n".join(texts)

    except PermissionError:
        return "错误：没有权限读取这个 PDF 文件"
    except Exception as e:
        return f"错误：PDF 读取失败：{e}"


def read_docx(path: Path) -> str:
    try:
        document = Document(str(path))
        texts = []

        for paragraph in document.paragraphs:
            if paragraph.text:
                texts.append(paragraph.text)

        if len(texts) == 0:
            return "错误：未能从 DOCX 中提取到文本"

        return "\n".join(texts)

    except PermissionError:
        return "错误：没有权限读取这个 DOCX 文件"
    except Exception as e:
        return f"错误：DOCX 读取失败：{e}"


def read_document(path: Path) -> str:
    error = validate_file_path(path)
    if error is not None:
        return error

    suffix = path.suffix.lower()

    if suffix == ".txt":
        return read_text_file(path)
    elif suffix == ".pdf":
        return read_pdf(path)
    elif suffix == ".docx":
        return read_docx(path)
    else:
        return f"错误：暂不支持这种文件格式：{path.suffix}"
