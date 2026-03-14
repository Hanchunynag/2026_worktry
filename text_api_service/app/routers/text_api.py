from fastapi import APIRouter

from app.schemas.text_models import (
    AnalyzeRequest,
    AnalyzeResponse,
    EchoRequest,
    EchoResponse,
    HealthResponse,
    PingResponse,
    SumRequest,
    SumResponse,
    VersionResponse,
)
from app.services.text_service import analyze_text, echo_text, get_sum_result


router = APIRouter()


@router.get("/ping", response_model=PingResponse)
def ping() -> PingResponse:
    return PingResponse(message="pong")


@router.post("/echo", response_model=EchoResponse)
def echo(request: EchoRequest) -> EchoResponse:
    echoed_text = echo_text(request.text)
    return EchoResponse(text=echoed_text)


@router.post("/sum", response_model=SumResponse)
def sum_numbers(request: SumRequest) -> SumResponse:
    result = get_sum_result(request.a, request.b)
    return SumResponse(result=result)


@router.post("/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    analysis_result = analyze_text(request.text)
    return AnalyzeResponse(**analysis_result)


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get("/version", response_model=VersionResponse)
def version() -> VersionResponse:
    return VersionResponse(version="0.1.0")
