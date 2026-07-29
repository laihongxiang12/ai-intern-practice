from pathlib import Path

from file_utils import read_docx, read_pdf, read_text_file


SUPPORTED_SUFFIXES = {".txt", ".md", ".pdf", ".docx"}


def parse_document_text(path: Path) -> str:
    suffix = path.suffix.lower()

    if suffix not in SUPPORTED_SUFFIXES:
        raise ValueError(f"暂不支持这种文件格式：{suffix}")

    if suffix in {".txt", ".md"}:
        text = read_text_file(path)
    elif suffix == ".pdf":
        text = read_pdf(path)
    else:
        text = read_docx(path)

    if text.startswith("错误："):
        raise ValueError(text)

    cleaned_text = text.strip()
    if not cleaned_text:
        raise ValueError("文档内容为空，无法入库")

    return cleaned_text

