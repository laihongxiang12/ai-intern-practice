from pathlib import Path
import sys

from pypdf import PdfReader
from docx import Document


def read_txt(path: Path) -> str:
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
    if not path.exists():
        return "错误：文件不存在"

    if not path.is_file():
        return "错误：这不是一个文件"

    suffix = path.suffix.lower()

    if suffix == ".txt":
        return read_txt(path)
    elif suffix == ".pdf":
        return read_pdf(path)
    elif suffix == ".docx":
        return read_docx(path)
    else:
        return f"错误：暂不支持这种文件格式：{path.suffix}"


def main():
    if len(sys.argv) < 2:
        print("用法：python read_file.py samples/sample.txt")
        return

    file_path = Path(sys.argv[1])
    content = read_document(file_path)

    if content.startswith("错误："):
        print(content)
        return

    print("===== 文件读取结果 =====")
    print(f"文件名：{file_path.name}")
    print(f"字符数：{len(content)}")
    print("===== 内容预览 =====")
    print(content[:500])


if __name__ == "__main__":
    main()