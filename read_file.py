from pathlib import Path
import sys

from file_utils import get_file_info, read_document


def main():
    if len(sys.argv) < 2:
        print("用法：python read_file.py samples/sample.txt")
        return

    file_path = Path(sys.argv[1])
    content = read_document(file_path)

    if content.startswith("错误："):
        print(content)
        return

    file_info = get_file_info(file_path)

    print("===== 文件读取结果 =====")
    print(f"文件名：{file_info['name']}")
    print(f"文件类型：{file_info['suffix']}")
    print(f"文件大小：{file_info['size']} bytes")
    print(f"字符数：{len(content)}")
    print("===== 内容预览 =====")
    print(content[:500])


if __name__ == "__main__":
    main()
