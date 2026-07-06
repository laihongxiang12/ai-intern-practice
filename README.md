# AI Intern Practice

这是一个用于 AI 应用后端 / RAG / Agent 实习准备的 Python 练习项目。

当前项目实现了一个命令行文档读取工具，支持读取 TXT、PDF、DOCX 文件，并输出文件名、字符数和内容预览；使用 `--show-info` 时额外输出文件类型和文件大小。

项目现在同时包含一个最小 FastAPI Web API，提供健康检查和模拟问答接口，并通过 Swagger UI 展示自动生成的接口文档。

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
* 包含一个最小 FastAPI Web API。
* 支持 GET `/health` 健康检查接口。
* 支持 POST `/chat` 模拟问答接口，当前只返回 mock answer，不调用真实大模型。
* 支持通过 `/docs` 查看和测试 Swagger UI 自动接口文档。

## 环境要求

* WSL 2 Ubuntu
* Python 3.10+
* pip
* Git
* FastAPI + Uvicorn

本项目目前主要在 WSL 2 Ubuntu 环境中开发和运行。

## 项目结构

```text
ai-intern-practice/
├── app/
│   ├── __init__.py
│   └── main.py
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

- `read_file.py`：CLI 命令行入口。
- `file_utils.py`：文件路径检查与 TXT、PDF、DOCX 读取工具函数。
- `app/main.py`：FastAPI Web API 入口，包含当前的请求模型和路由。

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

## CLI 使用方式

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

同时控制 TXT 内容预览长度并显示完整文件信息：

```bash
python read_file.py samples/sample.txt --preview-length 20 --show-info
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

## 启动 FastAPI 服务

在项目根目录并激活虚拟环境后执行：

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

参数说明：

- `app.main` 表示 `app/main.py` 模块。
- `:app` 表示 `main.py` 中名为 `app` 的 FastAPI 实例。
- `--host 0.0.0.0` 让服务监听所有网络接口。
- `--port 8010` 指定本地开发端口为 8010。
- `--reload` 用于开发阶段，保存代码后自动重载服务。

服务启动后访问地址为：

```text
http://127.0.0.1:8010
```

## API 测试示例

### 测试 GET /health

```bash
curl -i http://127.0.0.1:8010/health
```

预期 response body：

```json
{"status":"ok","service":"ai-intern-practice"}
```

### 测试 POST /chat

```bash
curl -i -X POST http://127.0.0.1:8010/chat \
  -H 'Content-Type: application/json' \
  -d '{"question":"什么是 RAG？"}'
```

预期 response body：

```json
{"question":"什么是 RAG？","answer":"mock answer"}
```

当前 `/chat` 只返回模拟答案，不调用真实大模型。

### 测试缺少 question 字段

```bash
curl -i -X POST http://127.0.0.1:8010/chat \
  -H 'Content-Type: application/json' \
  -d '{}'
```

该请求会返回 422，因为 `ChatRequest` 要求 `question` 是必填字段。

## Swagger UI

浏览器访问：

```text
http://127.0.0.1:8010/docs
```

Swagger UI 是 FastAPI 根据路由自动生成的接口文档页面，可以直接测试 GET `/health` 和 POST `/chat`。Swagger 和 curl 都是 HTTP 客户端：Swagger 使用网页交互，curl 使用命令行。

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

### `app/main.py`

FastAPI Web API 入口，当前负责：

* 创建 FastAPI 应用实例。
* 定义 `ChatRequest` 请求模型。
* 提供 GET `/health` 健康检查接口。
* 提供 POST `/chat` 模拟问答接口。

## 已知限制

* TXT 默认按 UTF-8 编码读取，非 UTF-8 文件可能读取失败。
* PDF 只支持可提取文字的 PDF，扫描版 PDF 暂不支持 OCR。
* DOCX 当前只读取普通段落，不处理表格、图片和复杂样式。
* 当前项目同时提供 CLI 和最小 Web API，但文档读取能力尚未接入 FastAPI 接口。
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

### Day 4

* 安装 FastAPI 和 Uvicorn。
* 新增 `app/main.py` 作为 Web API 入口。
* 实现 GET `/health` 健康检查接口。
* 实现 POST `/chat` 模拟问答接口。
* 使用 curl 和 Swagger UI 测试接口。
* 观察并解释缺少 `question` 字段导致的 422。
* 回归测试原有 CLI 文档读取功能，确认 `read_file.py` 正常。

## 后续计划

* 把现有文档读取能力接入 FastAPI。
* 增加 POST `/read` 文档读取接口。
* 将路由和请求模型拆分到 `routers/`、`schemas/`。
* 为 CLI 和 API 增加自动化测试。
* 增加 Markdown 等更多文件格式支持。
* 后续加入文档切分、向量化和检索，逐步接入 RAG。
* 后续将问答接口接入真实大模型，并作为 Agent 工具使用。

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
