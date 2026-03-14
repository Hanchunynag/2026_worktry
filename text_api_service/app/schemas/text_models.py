from pydantic import BaseModel, Field


class PingResponse(BaseModel):
    message: str = Field(..., description="ping 接口返回的消息")


class EchoRequest(BaseModel):
    text: str = Field(..., description="要原样返回的文本")


class EchoResponse(BaseModel):
    text: str = Field(..., description="原样返回的文本")


class SumRequest(BaseModel):
    a: float = Field(..., description="第一个数字")
    b: float = Field(..., description="第二个数字")


class SumResponse(BaseModel):
    result: float = Field(..., description="两个数字相加的结果")


class AnalyzeRequest(BaseModel):
    text: str = Field(..., description="要分析的文本")


class AnalyzeResponse(BaseModel):
    original_text: str = Field(..., description="原始文本")
    character_count: int = Field(..., description="字符数")
    word_count: int = Field(..., description="单词数")
    sentence_count: int = Field(..., description="句子数")
    keywords: list[str] = Field(..., description="关键词列表")


class HealthResponse(BaseModel):
    status: str = Field(..., description="服务状态")


class VersionResponse(BaseModel):
    version: str = Field(..., description="服务版本号")
