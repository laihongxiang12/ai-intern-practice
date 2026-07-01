# ai-intern-practice

这是一个用于 AI 应用后端 / RAG / Agent 实习准备的 Python 练习项目。

Day 1 目标：实现一个命令行文档读取脚本 `read_file.py`，支持读取 TXT、PDF、DOCX 文件，并输出文件名、字符数和内容预览。

## 环境要求

- WSL 2 Ubuntu
- Python 3.10+
- pip
- Git

## 安装依赖

进入项目目录：

```bash
cd ~/projects/day1/ai-intern-practice
```

创建并激活虚拟环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
```

安装依赖：

```bash
python -m pip install -r requirements.txt
```

## 运行方法

读取 TXT 文件：

```bash
python read_file.py samples/sample.txt
```

读取 PDF 文件：

```bash
python read_file.py samples/sample.pdf
```

读取 DOCX 文件：

```bash
python read_file.py samples/sample.docx
```

测试不支持格式：

```bash
python read_file.py samples/test.jpg
```

## 支持格式

| 格式 | 状态 | 说明 |
| --- | --- | --- |
| TXT | 支持 | 使用 UTF-8 读取 |
| PDF | 支持 | 使用 pypdf 提取文本 |
| DOCX | 支持 | 使用 python-docx 提取段落文本 |

## 已知限制

- TXT 默认按 UTF-8 读取，非 UTF-8 文件可能读取失败。
- PDF 只支持可提取文字的 PDF，扫描版 PDF 暂不支持 OCR。
- DOCX 目前只读取普通段落，不处理表格、图片和复杂样式。
- 当前项目是命令行脚本，还不是 Web API。

## 项目结构

```text
ai-intern-practice/
├── read_file.py
├── samples/
│   ├── sample.txt
│   ├── sample.pdf
│   ├── sample.docx
│   └── test.jpg
├── requirements.txt
├── .gitignore
└── README.md
```

## Day 1 完成内容

- 创建 Python 虚拟环境 `.venv`
- 使用 `pathlib.Path` 处理文件路径
- 使用 `sys.argv` 接收命令行参数
- 实现 TXT 文件读取
- 扩展 PDF 和 DOCX 文本提取
- 添加基础异常处理
- 添加 `.gitignore`
- 生成 `requirements.txt`
- 准备使用 Git 管理项目
