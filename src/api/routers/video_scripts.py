from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from typing import List, Optional
import uuid
import time

from ...models.schemas import (
    ScriptRequest,
    ScriptResponse,
    VideoIdea,
    BatchRequest,
    BatchResponse,
    ErrorResponse
)
from ...utils.logger import logger, LogContext
from ...core.agent import ZeldaVideoAgent, get_agent


router = APIRouter()


@router.post("/generate", response_model=ScriptResponse)
async def generate_script(
    request: ScriptRequest,
    background_tasks: BackgroundTasks,
    agent: ZeldaVideoAgent = Depends(get_agent)
):
    """生成视频文案"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="generate_script"):
        try:
            logger.info(
                "Generating script",
                topic=request.topic,
                game=request.game,
                video_type=request.video_type
            )
            
            start_time = time.time()
            
            # 生成文案
            response = await agent.generate_script(request)
            
            process_time = time.time() - start_time
            
            logger.info(
                "Script generated successfully",
                script_id=response.script_id,
                process_time=process_time
            )
            
            # 异步记录分析数据
            background_tasks.add_task(
                record_analytics,
                response.script_id,
                request,
                process_time
            )
            
            return response
            
        except Exception as exc:
            logger.error(
                "Failed to generate script",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to generate script: {str(exc)}"
            )


@router.post("/ideas/generate", response_model=List[VideoIdea])
async def generate_ideas(
    request: ScriptRequest,
    count: int = 3,
    agent: ZeldaVideoAgent = Depends(get_agent)
):
    """生成视频创意"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="generate_ideas"):
        try:
            logger.info(
                "Generating ideas",
                topic=request.topic,
                count=count
            )
            
            # 生成创意
            ideas = await agent.generate_ideas(request, count)
            
            logger.info(
                "Ideas generated successfully",
                idea_count=len(ideas)
            )
            
            return ideas
            
        except Exception as exc:
            logger.error(
                "Failed to generate ideas",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to generate ideas: {str(exc)}"
            )


@router.post("/batch/generate", response_model=BatchResponse)
async def batch_generate(
    batch_request: BatchRequest,
    background_tasks: BackgroundTasks,
    agent: ZeldaVideoAgent = Depends(get_agent)
):
    """批量生成文案"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="batch_generate"):
        try:
            logger.info(
                "Batch generating scripts",
                request_count=len(batch_request.requests)
            )
            
            start_time = time.time()
            
            # 批量生成
            results = await agent.batch_generate(
                batch_request.requests,
                parallel=batch_request.parallel
            )
            
            process_time = time.time() - start_time
            
            # 统计结果
            success_count = len([r for r in results if r is not None])
            failed_count = len(batch_request.requests) - success_count
            
            logger.info(
                "Batch generation completed",
                success_count=success_count,
                failed_count=failed_count,
                total_time=process_time
            )
            
            return BatchResponse(
                results=results,
                total_time=process_time,
                success_count=success_count,
                failed_count=failed_count
            )
            
        except Exception as exc:
            logger.error(
                "Batch generation failed",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Batch generation failed: {str(exc)}"
            )


@router.get("/{script_id}")
async def get_script(script_id: str):
    """获取已生成的文案"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="get_script"):
        try:
            logger.info("Getting script", script_id=script_id)
            
            # TODO: 从数据库获取文案
            # script = await get_script_from_db(script_id)
            
            # if not script:
            #     raise HTTPException(status_code=404, detail="Script not found")
            
            # return script
            
            # 临时返回示例
            raise HTTPException(
                status_code=501,
                detail="Not implemented yet"
            )
            
        except HTTPException:
            raise
        except Exception as exc:
            logger.error(
                "Failed to get script",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to get script: {str(exc)}"
            )


@router.get("/")
async def list_scripts(
    page: int = 1,
    limit: int = 20,
    game: Optional[str] = None,
    video_type: Optional[str] = None
):
    """列出文案"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="list_scripts"):
        try:
            logger.info(
                "Listing scripts",
                page=page,
                limit=limit,
                game=game,
                video_type=video_type
            )
            
            # TODO: 从数据库列出文案
            # scripts = await list_scripts_from_db(
            #     page=page,
            #     limit=limit,
            #     game=game,
            #     video_type=video_type
            # )
            
            # return scripts
            
            # 临时返回示例
            raise HTTPException(
                status_code=501,
                detail="Not implemented yet"
            )
            
        except HTTPException:
            raise
        except Exception as exc:
            logger.error(
                "Failed to list scripts",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to list scripts: {str(exc)}"
            )


async def record_analytics(
    script_id: str,
    request: ScriptRequest,
    process_time: float
):
    """记录分析数据（异步）"""
    try:
        # TODO: 将分析数据保存到数据库
        logger.info(
            "Recording analytics",
            script_id=script_id,
            process_time=process_time
        )
        
    except Exception as exc:
        logger.error(
            "Failed to record analytics",
            error=str(exc),
            exc_info=True
        )