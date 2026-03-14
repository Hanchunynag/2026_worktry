from fastapi import FastAPI

from app.routers.text_api import router as text_api_router
from app.core.logging_config import logger


app = FastAPI(
    title="Text API Service",
    version="0.1.0",
)

app.include_router(text_api_router)

logger.info("Text API Service 已完成初始化")
