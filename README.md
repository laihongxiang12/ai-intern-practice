# AI Intern Practice

AI Intern Practice 是一个面向 **AI 应用后端 / RAG / Agent 实习** 的练习项目。

项目从命令行文档读取工具起步，现在已经扩展为一个最小可运行的 FastAPI RAG 后端雏形：支持文档读取、文档入库、文本切分、本地向量检索，并通过 `/chat` 返回模拟问答结果和来源片段。

当前版本不调用真实大模型 API，回答由本地 mock LLM 生成；这样可以在没有 API key 的情况下稳定跑通完整 RAG 链路。后续可以把 `app/services/rag.py` 中的 mock answer 替换为真实 LLM 调用。

## 当前功能

### CLI 文档读取

- 支持命令行读取 TXT、PDF、DOCX 文件。
- 支持 `--preview-length` 控制内容预览长度。
- 支持 `--show-info` 输出文件类型和文件大小。
- 对不存在文件、不支持格式、非 UTF-8 文本给出错误提示。

### FastAPI Web API

- `GET /health`：健康检查。
- `POST /chat`：基于本地文档检索返回模拟 RAG 问答结果。
- `POST /documents/upload`：上传文档内容并入库。
- `GET /documents`：查看已入库文档。
- `GET /documents/{document_id}`：查看单个文档信息。
- `GET /documents/{document_id}/chunks`：查看文档切分后的 chunk。
- `GET /docs`：Swagger UI 自动接口文档。

### RAG 雏形

- 文档解析：TXT、Markdown、PDF、DOCX。
- 文本切分：固定长度 chunk + overlap。
- Embedding：本地哈希向量，便于无 API key 演示。
- 检索：cosine similarity + top_k。
- 回答：返回 `answer + sources`，sources 中包含相关 chunk。
- Chain 封装：`SimpleRAGChain` 提供类似 LangChain 的 `invoke()` 调用方式，后续方便替换为 LangChain Runnable。

## 技术栈

- Python 3.12
- FastAPI
- Uvicorn
- SQLite
- SQLAlchemy
- python-multipart
- httpx
- pypdf
- python-docx
- pathlib / argparse / unittest

说明：当前项目使用 SQLite 作为本地数据库，使用 SQLAlchemy ORM 管理数据库连接、表结构和查询逻辑。

## 项目结构

```text
ai-intern-practice/
├── app/
│   ├── main.py                  # FastAPI 应用入口
│   ├── config.py                # 路径、chunk 参数等配置
│   ├── database.py              # SQLAlchemy engine / Session / Base
│   ├── models.py                # Document / DocumentChunk ORM 模型
│   ├── crud.py                  # 基于 SQLAlchemy Session 的数据库增查逻辑
│   ├── routers/
│   │   ├── health.py            # /health
│   │   ├── chat.py              # /chat
│   │   └── documents.py         # /documents/*
│   ├── schemas/
│   │   ├── chat.py              # chat 请求/响应模型
│   │   └── documents.py         # document 响应模型
│   └── services/
│       ├── file_parser.py       # TXT/MD/PDF/DOCX 解析
│       ├── text_splitter.py     # 文本切分
│       ├── embeddings.py        # 本地 embedding 和相似度
│       └── rag.py               # 检索、prompt、mock answer、RAG Chain
├── data/
│   └── uploads/                 # 运行时上传文件目录，文件不提交到 Git
├── samples/                     # 示例文件
├── tests/
│   ├── test_api.py              # FastAPI 接口自动化测试
│   └── test_services.py         # 文本切分和 embedding 单元测试
├── read_file.py                 # CLI 命令行入口
├── file_utils.py                # 文件读取工具函数
├── requirements.txt
├── .gitignore
└── README.md
```

## 安装与启动

进入 WSL 项目目录：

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

启动 FastAPI 服务：

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

参数说明：

- `app.main` 表示 `app/main.py` 模块。
- `:app` 表示 `main.py` 中的 FastAPI 实例变量。
- `--host 0.0.0.0` 让 WSL 服务可以被 Windows 浏览器访问。
- `--port 8010` 是当前本地开发端口。
- `--reload` 用于开发阶段自动重载。

启动后访问：

```text
http://127.0.0.1:8010
```

Swagger UI：

```text
http://127.0.0.1:8010/docs
```

## CLI 使用方式

查看帮助：

```bash
python read_file.py --help
```

读取 TXT：

```bash
python read_file.py samples/sample.txt
```

控制预览长度：

```bash
python read_file.py samples/sample.txt --preview-length 20
```

显示文件信息：

```bash
python read_file.py samples/sample.txt --preview-length 20 --show-info
```

读取 PDF / DOCX：

```bash
python read_file.py samples/sample.pdf --preview-length 100 --show-info
python read_file.py samples/sample.docx --preview-length 100 --show-info
```

## API 测试示例

### 健康检查

```bash
curl -i http://127.0.0.1:8010/health
```

预期 response body：

```json
{"status":"ok","service":"ai-intern-practice"}
```

### 上传文档

当前上传接口使用标准 multipart 表单上传文件：

```bash
curl -i -X POST http://127.0.0.1:8010/documents/upload \
  -F "file=@samples/sample.txt"
```

预期 response body 类似：

```json
{
  "document": {
    "id": 1,
    "filename": "sample.txt",
    "suffix": ".txt",
    "file_size": 255,
    "text_length": 115,
    "preview": "你好，这是 Day 1 的第一个测试文件。",
    "created_at": "2026-07-29T07:30:53"
  },
  "chunk_count": 1
}
```

### 查看文档列表

```bash
curl -i http://127.0.0.1:8010/documents
```

### 查看文档 chunks

```bash
curl -i http://127.0.0.1:8010/documents/1/chunks
```

### RAG 问答

先上传至少一个文档，再请求 `/chat`：

```bash
curl -i -X POST http://127.0.0.1:8010/chat \
  -H 'Content-Type: application/json' \
  -d '{"question":"这个项目支持什么文件？","top_k":3}'
```

预期 response body 类似：

```json
{
  "question": "这个项目支持什么文件？",
  "answer": "这是基于本地文档检索生成的模拟回答。...",
  "sources": [
    {
      "document_id": 1,
      "document_name": "sample.txt",
      "chunk_id": 1,
      "chunk_index": 0,
      "score": 0.42,
      "content_preview": "你好，这是 Day 1 的第一个测试文件。"
    }
  ]
}
```

### 请求体验证

缺少 `question` 会返回 422：

```bash
curl -i -X POST http://127.0.0.1:8010/chat \
  -H 'Content-Type: application/json' \
  -d '{}'
```

## RAG 流程

```mermaid
flowchart LR
    A["上传文档"] --> B["解析文本"]
    B --> C["切分 chunk"]
    C --> D["本地 embedding"]
    D --> E["SQLite 存储文档和 chunks"]
    F["用户问题"] --> G["问题 embedding"]
    G --> H["TopK 相似度检索"]
    E --> H
    H --> I["拼接 prompt"]
    I --> J["mock LLM 生成回答"]
    J --> K["返回 answer + sources"]
```

## 运行测试

运行单元测试：

```bash
python -m unittest discover -s tests
```

快速回归 CLI：

```bash
python read_file.py samples/sample.txt --preview-length 20 --show-info
```

快速回归 API：

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

然后在另一个终端执行：

```bash
curl http://127.0.0.1:8010/health
```

## 已知限制

- 当前 `/chat` 返回 mock answer，不调用真实大模型。
- 当前 embedding 是本地哈希向量，适合学习 RAG 流程，不等价于真实语义向量。
- SQLite 适合本地练习和 demo，不适合高并发生产环境；当前通过 SQLAlchemy 封装，后续可切换到 PostgreSQL 等数据库。
- PDF 只支持可提取文字的 PDF，扫描版 PDF 暂不支持 OCR。
- DOCX 当前只读取普通段落，不处理表格、图片和复杂样式。

## 开发记录

### Day 1

- 创建 Python 虚拟环境 `.venv`。
- 使用 `pathlib.Path` 处理文件路径。
- 使用 `sys.argv` 接收命令行参数。
- 实现 TXT 文件读取。
- 扩展 PDF 和 DOCX 文本提取。
- 添加基础异常处理、`.gitignore` 和 `requirements.txt`。
- 使用 Git 管理项目。

### Day 2

- 学习 Linux 基础命令和 Git 工作流。
- 将文件读取逻辑从 `read_file.py` 拆分到 `file_utils.py`。
- 改进 README，使项目更容易运行和理解。

### Day 3

- 使用 `argparse` 改造命令行入口。
- 支持位置参数 `file_path`。
- 支持 `--preview-length` 控制内容预览长度。
- 支持 `--show-info` 显示文件类型和文件大小。
- 支持 `-h` / `--help` 自动生成命令行帮助。
- 对 `--preview-length` 增加正整数校验。

### Day 4

- 安装 FastAPI 和 Uvicorn。
- 新增 `app/main.py` 作为 Web API 入口。
- 实现 GET `/health` 健康检查接口。
- 实现 POST `/chat` 模拟问答接口。
- 使用 curl 和 Swagger UI 测试接口。
- 回归测试原有 CLI 文档读取功能。

### Week 1–2

- 拆分 `routers/`、`schemas/`、`services/`。
- 新增 SQLite 数据库存储。
- 使用 SQLAlchemy ORM 重构数据库访问层。
- 使用 multipart 标准表单方式上传文档。
- 新增文档上传、文档列表、文档详情、chunk 查看接口。
- 支持 TXT、Markdown、PDF、DOCX 文档解析。
- 上传文档后自动写入数据库并切分 chunk。

### Week 3–4

- 实现本地 embedding。
- 实现 cosine similarity TopK 检索。
- 将 `/chat` 从固定 mock answer 升级为基于本地文档检索的 mock RAG answer。
- 返回 `answer + sources`，便于解释回答来源。
- 新增 `SimpleRAGChain.invoke()`，为后续 LangChain 重构预留结构。
- 新增 `unittest` 单元测试。
- 新增 FastAPI API 自动化测试，覆盖健康检查、文档上传、文档列表、chunk 查询、RAG 问答和 422 校验。
- README 增加 RAG 流程图、接口说明和回归测试方式。

## 后续计划

- 把 mock answer 替换为真实大模型调用。
- 把本地哈希 embedding 替换为真实 embedding 模型。
- 增加删除文档、重新索引、按文档过滤检索等接口。
- 增加更多 API 测试和错误处理。
- 接入 LangChain / LlamaIndex 进行 RAG 重构。
- 增加 Agent tools，例如 `search_docs_tool`、`document_count_tool`、`calculator_tool`。

## 项目定位

这个项目不是一个完整商业 AI 产品，而是一个面向实习投递的 RAG 后端练习项目。

它现在已经能展示这些能力：

- Python 项目拆分和命令行工具开发。
- FastAPI 路由、请求模型、响应模型和 Swagger 文档。
- SQLite + SQLAlchemy 本地持久化。
- 文档解析、文本切分和检索链路。
- RAG 的基本工程流程：upload → parse → chunk → embed → retrieve → answer。
- README、测试、Git 提交这些工程习惯。
