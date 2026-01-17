from fastapi import FastAPI, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import uuid
import time

from .utils.config import get_settings
from .utils.logger import logger, LogContext
from .api.routers import video_scripts, knowledge_base
from .models.schemas import ErrorResponse


settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时
    logger.info("Starting Zelda Video Agent API")
    
    # 初始化数据库连接等
    # TODO: 初始化数据库连接池
    
    yield
    
    # 关闭时
    logger.info("Shutting down Zelda Video Agent API")
    # TODO: 关闭数据库连接等


# 创建FastAPI应用
app = FastAPI(
    title="塞尔达传说视频文案AI Agent",
    description="专门用于创作塞尔达传说游戏相关视频文案的AI agent",
    version="0.1.0",
    lifespan=lifespan,
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.debug else [],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 请求ID中间件
@app.middleware("http")
async def add_request_id(request: Request, call_next):
    """为每个请求添加唯一ID"""
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id
    
    # 记录请求开始
    start_time = time.time()
    
    with LogContext(logger, request_id=request_id, path=request.url.path):
        logger.info("Request started", method=request.method)
        
        try:
            response = await call_next(request)
            
            # 记录请求完成
            process_time = time.time() - start_time
            response.headers["X-Process-Time"] = str(process_time)
            response.headers["X-Request-ID"] = request_id
            
            logger.info(
                "Request completed",
                status_code=response.status_code,
                process_time=process_time
            )
            
            return response
            
        except Exception as exc:
            # 记录异常
            logger.error(
                "Request failed",
                error=str(exc),
                exc_info=True
            )
            
            # 返回错误响应
            return JSONResponse(
                status_code=500,
                content=ErrorResponse(
                    error="InternalServerError",
                    detail="An internal server error occurred",
                    request_id=request_id
                ).dict()
            )


# 健康检查端点
@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "service": "zelda-video-agent",
        "version": "0.1.0",
        "timestamp": time.time()
    }


# 根端点
@app.get("/")
async def root():
    """根端点"""
    return {
        "message": "Welcome to Zelda Video Agent API",
        "docs": "/docs" if settings.debug else None,
        "version": "0.1.0"
    }


# 注册路由
app.include_router(
    video_scripts.router,
    prefix="/api/v1/scripts",
    tags=["video-scripts"]
)

app.include_router(
    knowledge_base.router,
    prefix="/api/v1/knowledge",
    tags=["knowledge-base"]
)


# 自定义异常处理器
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """全局异常处理器"""
    request_id = getattr(request.state, "request_id", "unknown")
    
    logger.error(
        "Unhandled exception",
        error=str(exc),
        request_id=request_id,
        exc_info=True
    )
    
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            error="InternalServerError",
            detail="An unexpected error occurred",
            request_id=request_id
        ).dict()
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "src.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )