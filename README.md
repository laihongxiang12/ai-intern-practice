# AI Intern Practice

这是一个用于 AI 应用后端 / RAG / Agent 实习准备的 Python 练习项目。

当前项目实现了一个命令行文档读取工具，支持读取 TXT、PDF、DOCX 文件，并输出文件名、字符数和内容预览；使用 `--show-info` 时额外输出文件类型和文件大小。

项目已经将命令行入口和文件读取逻辑拆分：

* `read_file.py`：负责接收命令行参数并展示结果。
* `file_utils.py`：负责路径检查、文件信息获取和不同格式文件读取。

## 当前功能

* 支持从命令行传入文件路径。
* 支持读取 TXT 文件内容。
* 支持提取 PDF 文件中的文本。
* 支持提取 DOCX 文件中的段落文本。
* 支持输出文件名、字符数和内容预览，并通过 `--show-info` 显示文件类型和文件大小。
* 支持对不存在的文件给出错误提示。
* 支持对暂不支持的文件格式给出错误提示。
* 将文件读取逻辑拆分到 `file_utils.py`，便于后续复用和维护。

## 环境要求

* WSL 2 Ubuntu
* Python 3.10+
* pip
* Git

本项目目前主要在 WSL 2 Ubuntu 环境中开发和运行。

## 项目结构

```text
ai-intern-practice/
├── read_file.py
├── file_utils.py
├── samples/
│   ├── sample.txt
│   ├── sample.pdf
│   ├── sample.docx
│   └── test.jpg
├── requirements.txt
├── .gitignore
└── README.md
```

## 安装步骤

### 方式一：克隆 GitHub 仓库

```bash
git clone https://github.com/laihongxiang12/ai-intern-practice.git
cd ai-intern-practice
```

### 方式二：进入本地已有项目目录

如果项目已经存在于 WSL 中，可以直接进入项目目录：

```bash
cd ~/projects/day1/ai-intern-practice
```

### 创建并激活虚拟环境

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 安装依赖

```bash
python -m pip install -r requirements.txt
```

## 运行方式

查看帮助信息：

```bash
python read_file.py --help
```

读取 TXT 文件：

```bash
python read_file.py samples/sample.txt
```

控制内容预览长度：

```bash
python read_file.py samples/sample.txt --preview-length 20
```

显示更完整的文件信息：

```bash
python read_file.py samples/sample.pdf --preview-length 100 --show-info
```

其他文件格式仍可使用相同方式读取：

```bash
python read_file.py samples/sample.docx
```

测试不支持的文件格式和不存在的文件：

```bash
python read_file.py samples/test.jpg
python read_file.py samples/not-exist.txt
```

## 命令行参数

| 参数 | 是否必填 | 说明 |
| --- | --- | --- |
| `file_path` | 是 | 要读取的文件路径，例如 `samples/sample.txt` |
| `--preview-length` | 否 | 内容预览字符数，默认 200，必须是正整数 |
| `--show-info` | 否 | 显示更完整的文件信息，例如文件类型和文件大小 |
| `-h, --help` | 否 | 查看帮助信息 |

## 输出示例

默认读取 TXT 文件时，输出类似：

```text
===== 文件读取结果 =====
文件名：sample.txt
字符数：115
===== 内容预览 =====
你好，这是 Day 1 的第一个测试文件。
...
```

使用 `--show-info` 时，输出类似：

```text
===== 文件读取结果 =====
文件名：sample.txt
文件类型：.txt
文件大小：255 bytes
字符数：115
===== 内容预览 =====
你好，这是 Day 1 的第一个测试文件。
...
```

读取不支持的文件格式时，输出类似：

```text
错误：暂不支持这种文件格式：.jpg
```

读取不存在的文件时，输出类似：

```text
错误：文件不存在
```

## 支持格式

| 格式            | 状态   | 说明                      |
| ------------- | ---- | ----------------------- |
| TXT           | 支持   | 使用 UTF-8 读取文本           |
| PDF           | 支持   | 使用 `pypdf` 提取文本         |
| DOCX          | 支持   | 使用 `python-docx` 提取段落文本 |
| JPG / PNG 等图片 | 暂不支持 | 当前项目不包含 OCR 能力          |

## 核心文件说明

### `read_file.py`

命令行入口文件，主要负责：

* 读取命令行参数。
* 调用 `file_utils.py` 中的工具函数。
* 输出文件信息和内容预览。
* 输出错误提示。

### `file_utils.py`

文件读取工具模块，主要包含：

* `validate_file_path(path)`：检查路径是否存在、是否为文件。
* `get_file_info(path)`：获取文件名、后缀和文件大小。
* `read_text_file(path)`：读取 TXT 文件。
* `read_pdf(path)`：读取 PDF 文件。
* `read_docx(path)`：读取 DOCX 文件。
* `read_document(path)`：根据文件后缀自动选择读取方式。

## 已知限制

* TXT 默认按 UTF-8 编码读取，非 UTF-8 文件可能读取失败。
* PDF 只支持可提取文字的 PDF，扫描版 PDF 暂不支持 OCR。
* DOCX 当前只读取普通段落，不处理表格、图片和复杂样式。
* 当前项目是命令行工具，还不是 Web API。
* 当前项目只做基础文档读取，还没有接入 RAG、向量数据库或 Agent 框架。

## 开发记录

### Day 1

* 创建 Python 虚拟环境 `.venv`。
* 使用 `pathlib.Path` 处理文件路径。
* 使用 `sys.argv` 接收命令行参数。
* 实现 TXT 文件读取。
* 扩展 PDF 和 DOCX 文本提取。
* 添加基础异常处理。
* 添加 `.gitignore`。
* 生成 `requirements.txt`。
* 使用 Git 管理项目。

### Day 2

* 学习 Linux 基础命令，包括 `pwd`、`ls`、`cd`、`mkdir`、`cp`、`mv`、`rm`、`find`、`grep`。
* 理解 Git 工作区、暂存区、本地仓库和远程仓库。
* 将文件读取逻辑从 `read_file.py` 拆分到 `file_utils.py`。
* 使用 `git add`、`git diff --staged`、`git commit` 记录代码重构。
* 将本地项目推送到 GitHub。
* 改进 README，使项目更容易被他人运行和理解。

### Day 3

* 使用 `argparse` 改造命令行入口。
* 支持位置参数 `file_path`。
* 支持 `--preview-length` 控制内容预览长度，默认值为 200。
* 支持 `--show-info` 显示文件类型和文件大小。
* 支持 `-h` / `--help` 自动生成命令行帮助。
* 对 `--preview-length` 增加正整数校验。

## 后续计划

* 增加更多文件类型支持，例如 Markdown。
* 为核心函数添加单元测试。
* 为命令行参数和核心文件读取流程补充自动化测试。
* 支持批量读取目录下的多个文件。
* 将文档读取结果保存为结构化 JSON。
* 后续接入简单 RAG 流程，例如文本切分、向量化和检索。
* 后续尝试封装成 FastAPI 服务。
* 后续尝试作为 Agent 工具函数使用。

## Git 使用记录

当前项目已经完成本地 Git 管理，并推送到 GitHub。

常用命令：

```bash
git status
git add read_file.py file_utils.py README.md
git commit -m "docs: update README for day 2"
git push
```

## 项目定位

这个项目不是完整的 AI 应用，而是 AI 应用后端 / RAG / Agent 实习准备过程中的基础练习项目。

当前重点是：

* 熟悉 Python 项目结构。
* 熟悉 Linux 命令行操作。
* 熟悉 Git 和 GitHub 工作流。
* 练习把代码拆分成入口文件和可复用模块。
* 为后续学习 RAG、Agent 工具调用和后端服务打基础。
