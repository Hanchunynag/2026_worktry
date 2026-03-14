# week1_python_fastapi_foundation

这是一个面向初学者的第 1 周学习项目，目标是用尽量少的代码，学习 Python 命令行脚本和 FastAPI 服务的基础结构。

项目包含两部分：

1. `text_stats.py`：一个命令行文本统计脚本
2. `text_api_service`：一个最小但分层清晰的 FastAPI 服务

## 项目简介

你可以通过这个项目学习下面这些知识点：

- `argparse`：解析命令行参数
- `pathlib.Path`：处理文件路径
- `json`：输出 JSON 格式数据
- `logging`：记录程序日志
- FastAPI：编写最小 Web API
- Pydantic：定义请求和响应模型
- router / schema / service 分层思想

## 目录结构说明

```text
week1_python_fastapi_foundation/
├─ README.md
├─ requirements.txt
├─ LEARNING_MAP.md
├─ linux_cheatsheet.md
├─ sample.txt
├─ text_stats.py
└─ text_api_service/
   ├─ app/
   │  ├─ __init__.py
   │  ├─ main.py
   │  ├─ routers/
   │  │  ├─ __init__.py
   │  │  └─ text_api.py
   │  ├─ schemas/
   │  │  ├─ __init__.py
   │  │  └─ text_models.py
   │  ├─ services/
   │  │  ├─ __init__.py
   │  │  └─ text_service.py
   │  └─ core/
   │     ├─ __init__.py
   │     └─ logging_config.py
   └─ run.sh
```

## 环境要求

- Python 3.10 及以上
- 可以使用 `pip`

## 安装步骤

先进入项目目录：

```bash
cd week1_python_fastapi_foundation
```

建议先创建虚拟环境：

```bash
python -m venv .venv
```

Windows 激活虚拟环境：

```bash
.venv\Scripts\activate
```

Linux / macOS 激活虚拟环境：

```bash
source .venv/bin/activate
```

安装依赖：

```bash
pip install -r requirements.txt
```

## 运行 CLI 的方法

文本模式：

```bash
python text_stats.py --input sample.txt --format text
```

JSON 模式：

```bash
python text_stats.py --input sample.txt --format json
```

如果文件不存在，会看到清晰的报错信息。

## 运行 FastAPI 服务的方法

方法 1：直接用 uvicorn

```bash
cd text_api_service
uvicorn app.main:app --reload
```

方法 2：使用 `run.sh`

```bash
cd text_api_service
bash run.sh
```

服务启动后，默认地址通常是：

```text
http://127.0.0.1:8000
```

在线接口文档：

```text
http://127.0.0.1:8000/docs
```

## 接口请求示例

### 1. GET /ping

请求：

```bash
curl http://127.0.0.1:8000/ping
```

返回：

```json
{"message":"pong"}
```

### 2. POST /echo

请求：

```bash
curl -X POST http://127.0.0.1:8000/echo \
  -H "Content-Type: application/json" \
  -d "{\"text\":\"hello\"}"
```

返回：

```json
{"text":"hello"}
```

### 3. POST /sum

请求：

```bash
curl -X POST http://127.0.0.1:8000/sum \
  -H "Content-Type: application/json" \
  -d "{\"a\":1,\"b\":2}"
```

返回：

```json
{"result":3}
```

### 4. POST /analyze

请求：

```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d "{\"text\":\"Hello world. Hello FastAPI.\"}"
```

返回示例：

```json
{
  "original_text": "Hello world. Hello FastAPI.",
  "character_count": 27,
  "word_count": 4,
  "sentence_count": 2,
  "keywords": ["hello", "world", "fastapi"]
}
```

### 5. GET /health

请求：

```bash
curl http://127.0.0.1:8000/health
```

返回：

```json
{"status":"ok"}
```

### 6. GET /version

请求：

```bash
curl http://127.0.0.1:8000/version
```

返回：

```json
{"version":"0.1.0"}
```

## 学习重点说明

- `text_stats.py` 适合学习“一个脚本如何从参数到输出完整跑通”
- `schemas` 目录适合学习“请求体和响应体怎么定义”
- `services` 目录适合学习“把业务逻辑从路由中拆出来”
- `routers` 目录适合学习“接口只负责收参、调业务、回结果”
- `main.py` 适合学习“FastAPI 应用入口如何组织”

## 常见报错排查

### 1. `python: can't open file`

通常是因为当前终端不在项目目录里。先执行：

```bash
cd week1_python_fastapi_foundation
```

### 2. `ModuleNotFoundError: No module named 'fastapi'`

说明依赖还没有安装：

```bash
pip install -r requirements.txt
```

### 3. `文件不存在`

运行 CLI 时，检查 `--input` 后面的文件路径是否正确。

### 4. `Address already in use`

说明 8000 端口已经被别的程序占用了。你可以先关闭旧服务，或者这样启动：

```bash
uvicorn app.main:app --reload --port 8001
```

### 5. `bash: command not found`

这是因为当前环境没有 Bash。Windows 用户可以直接执行：

```bash
uvicorn app.main:app --reload
```

## 适合怎么学

推荐先跑起来，再逐文件阅读。

先读：

1. `README.md`
2. `text_stats.py`
3. `text_api_service/app/main.py`
4. `text_api_service/app/schemas/text_models.py`
5. `text_api_service/app/services/text_service.py`
6. `text_api_service/app/routers/text_api.py`

如果你是第一次学 FastAPI，不要急着扩展功能，先把“每一层为什么存在”看明白。
