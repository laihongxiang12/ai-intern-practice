from pathlib import Path
import argparse

from file_utils import get_file_info, read_document


def main():
    parser = argparse.ArgumentParser(
        description="读取 TXT、PDF、DOCX 文件并输出内容预览"
    )

    parser.add_argument(
        "file_path",
        help="要读取的文件路径，例如 samples/sample.txt"
    )

    parser.add_argument(
        "--preview-length",
        type=int,
        default=200,
        help="内容预览的字符数，默认 200"
    )

    parser.add_argument(
        "--show-info",
        action="store_true",
        help="显示更完整的文件信息"
    )

    args = parser.parse_args()

    if args.preview_length <= 0:
        print("错误：--preview-length 必须是正整数")
        return

    file_path = Path(args.file_path)
    content = read_document(file_path)

    if content.startswith("错误："):
        print(content)
        return

    file_info = get_file_info(file_path)

    print("===== 文件读取结果 =====")
    print(f"文件名：{file_info['name']}")

    if args.show_info:
        print(f"文件类型：{file_info['suffix']}")
        print(f"文件大小：{file_info['size']} bytes")

    print(f"字符数：{len(content)}")
    print("===== 内容预览 =====")
    print(content[:args.preview_length])


if __name__ == "__main__":
    main()
