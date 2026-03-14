# LEARNING_MAP

这份文件是给学习者看的“阅读路线图”。建议不要一上来就读所有代码，而是按顺序阅读。

## 1. 推荐阅读顺序

1. `README.md`
2. `text_stats.py`
3. `text_api_service/app/main.py`
4. `text_api_service/app/schemas/text_models.py`
5. `text_api_service/app/services/text_service.py`
6. `text_api_service/app/routers/text_api.py`
7. `text_api_service/app/core/logging_config.py`

## 2. 每个文件学什么

### `README.md`

学习整个项目是做什么的、如何安装、如何运行、有哪些接口。

### `text_stats.py`

学习一个最小 CLI 脚本怎么组织：

- `argparse` 怎么收命令行参数
- `pathlib.Path` 怎么表示文件路径
- `json.dumps` 怎么输出 JSON
- `logging` 怎么打印日志
- `if __name__ == "__main__"` 为什么重要

### `text_api_service/app/main.py`

学习 FastAPI 应用入口：

- 如何创建 `FastAPI()` 实例
- 如何设置标题和版本
- 如何注册 router

### `text_api_service/app/schemas/text_models.py`

学习请求和响应模型：

- Pydantic 模型怎么定义字段
- 为什么接口参数不直接用普通 `dict`
- 一个接口为什么往往有 Request 和 Response 两种模型

### `text_api_service/app/services/text_service.py`

学习业务逻辑层：

- 什么叫“纯业务逻辑”
- 为什么文本分析逻辑要从路由里拆出去
- 如何做简单的字符数、单词数、句子数、关键词统计

### `text_api_service/app/routers/text_api.py`

学习路由层职责：

- 定义接口路径
- 接收请求体
- 调用 service 层
- 返回响应模型

### `text_api_service/app/core/logging_config.py`

学习基础日志配置：

- 为什么项目里通常会统一配置 logging
- 如何得到一个可复用的 logger

## 3. 初学者容易犯错点

### 1. 把 router 和 service 搞混

常见错误是把所有逻辑都写进接口函数里。这样代码会越来越乱。

更好的做法是：

- router 负责“接请求、调函数、回结果”
- service 负责“真正的业务逻辑”

### 2. 把 Pydantic 模型当成普通 dict

Pydantic 模型和普通字典很像，但不是一回事。

- 普通 `dict` 只是存数据
- Pydantic 模型还能做类型校验和文档生成

### 3. 不理解 `if __name__ == "__main__"` 的作用

这个判断的意思是：只有当你直接运行这个文件时，`main()` 才会执行。

这在 CLI 脚本里非常常见。

### 4. 把 `Path` 和字符串路径混用

`Path("sample.txt")` 不是普通字符串，但它更适合做文件操作。

例如：

```python
file_path = Path("sample.txt")
text = file_path.read_text(encoding="utf-8")
```

### 5. 误以为“分层”就是复杂

这个项目的分层很轻量：

- `main.py` 管应用入口
- `routers` 管接口
- `schemas` 管数据结构
- `services` 管业务逻辑

它不是为了炫技，而是为了让代码更容易读。

### 6. 忘记先安装依赖

如果你刚下载项目就直接运行 FastAPI，很容易遇到 `ModuleNotFoundError`。

先执行：

```bash
pip install -r requirements.txt
```

## 4. 建议练习顺序

1. 先运行 `text_stats.py`
2. 修改 `sample.txt`，观察统计结果变化
3. 启动 FastAPI 服务
4. 用浏览器打开 `/docs`
5. 用 `curl` 测试各个接口
6. 尝试自己新增一个接口，比如 `/word-count`

## 5. 学完这一轮后你应该能掌握什么

学完这个项目后，你应该能理解：

- 一个 Python 小项目的基本目录结构
- 一个 CLI 脚本从输入到输出的完整流程
- FastAPI 项目最常见的基础分层
- 为什么要把“数据结构”和“业务逻辑”分开
- 如何写一个最小但不是“乱写一团”的 API 服务
