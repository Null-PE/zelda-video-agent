from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
import uuid

from ...models.schemas import KnowledgeResult
from ...utils.logger import logger, LogContext
from ...knowledge.knowledge_base import get_knowledge_base


router = APIRouter()


@router.get("/query", response_model=KnowledgeResult)
async def query_knowledge(
    q: str = Query(..., description="查询内容", min_length=1, max_length=500),
    game: Optional[str] = Query(None, description="游戏作品"),
    limit: int = Query(5, description="返回结果数量", ge=1, le=20),
    similarity_threshold: float = Query(0.7, description="相似度阈值", ge=0, le=1)
):
    """查询塞尔达相关知识"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="query_knowledge"):
        try:
            logger.info(
                "Querying knowledge",
                query=q,
                game=game,
                limit=limit
            )
            
            # 获取知识库实例
            knowledge_base = get_knowledge_base()
            
            # 执行查询
            result = await knowledge_base.query(
                query=q,
                game=game,
                limit=limit,
                similarity_threshold=similarity_threshold
            )
            
            logger.info(
                "Knowledge query completed",
                result_count=len(result.sources),
                avg_relevance=sum(result.relevance_scores) / len(result.relevance_scores) if result.relevance_scores else 0
            )
            
            return result
            
        except Exception as exc:
            logger.error(
                "Failed to query knowledge",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to query knowledge: {str(exc)}"
            )


@router.get("/games")
async def list_games():
    """列出支持的游戏作品"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="list_games"):
        try:
            logger.info("Listing supported games")
            
            # TODO: 从知识库获取游戏列表
            games = [
                {
                    "id": "breath_of_the_wild",
                    "name": "塞尔达传说：旷野之息",
                    "release_year": 2017,
                    "platforms": ["Nintendo Switch", "Wii U"]
                },
                {
                    "id": "tears_of_the_kingdom",
                    "name": "塞尔达传说：王国之泪",
                    "release_year": 2023,
                    "platforms": ["Nintendo Switch"]
                },
                {
                    "id": "ocarina_of_time",
                    "name": "塞尔达传说：时之笛",
                    "release_year": 1998,
                    "platforms": ["Nintendo 64", "3DS"]
                },
                {
                    "id": "majoras_mask",
                    "name": "塞尔达传说：梅祖拉的假面",
                    "release_year": 2000,
                    "platforms": ["Nintendo 64", "3DS"]
                },
                {
                    "id": "twilight_princess",
                    "name": "塞尔达传说：黄昏公主",
                    "release_year": 2006,
                    "platforms": ["GameCube", "Wii", "Wii U"]
                },
                {
                    "id": "skyward_sword",
                    "name": "塞尔达传说：天空之剑",
                    "release_year": 2011,
                    "platforms": ["Wii", "Nintendo Switch"]
                },
                {
                    "id": "wind_waker",
                    "name": "塞尔达传说：风之杖",
                    "release_year": 2002,
                    "platforms": ["GameCube", "Wii U"]
                }
            ]
            
            return games
            
        except Exception as exc:
            logger.error(
                "Failed to list games",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to list games: {str(exc)}"
            )


@router.get("/topics")
async def list_topics(
    game: Optional[str] = Query(None, description="游戏作品")
):
    """列出知识主题"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="list_topics"):
        try:
            logger.info("Listing topics", game=game)
            
            # TODO: 从知识库获取主题列表
            topics = [
                {
                    "id": "characters",
                    "name": "角色",
                    "description": "游戏中的主要角色和NPC"
                },
                {
                    "id": "story",
                    "name": "剧情",
                    "description": "游戏主线剧情和支线任务"
                },
                {
                    "id": "gameplay",
                    "name": "游戏机制",
                    "description": "战斗、解谜、探索等游戏机制"
                },
                {
                    "id": "locations",
                    "name": "地点",
                    "description": "游戏中的地区和地点"
                },
                {
                    "id": "items",
                    "name": "物品",
                    "description": "武器、防具、道具等"
                },
                {
                    "id": "lore",
                    "name": "世界观",
                    "description": "游戏背景设定和世界观"
                },
                {
                    "id": "music",
                    "name": "音乐",
                    "description": "游戏配乐和音效"
                },
                {
                    "id": "development",
                    "name": "开发历程",
                    "description": "游戏开发背景和趣闻"
                }
            ]
            
            if game:
                # 过滤特定游戏的主题
                filtered_topics = [
                    topic for topic in topics
                    if topic["id"] in ["characters", "story", "gameplay", "locations", "items"]
                ]
                return filtered_topics
            
            return topics
            
        except Exception as exc:
            logger.error(
                "Failed to list topics",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to list topics: {str(exc)}"
            )


@router.get("/stats")
async def get_knowledge_stats():
    """获取知识库统计信息"""
    request_id = str(uuid.uuid4())
    
    with LogContext(logger, request_id=request_id, endpoint="get_knowledge_stats"):
        try:
            logger.info("Getting knowledge base statistics")
            
            # TODO: 从知识库获取统计信息
            stats = {
                "total_documents": 0,
                "games_covered": 7,
                "last_updated": "2026-01-17",
                "document_categories": {
                    "characters": 0,
                    "story": 0,
                    "gameplay": 0,
                    "locations": 0,
                    "items": 0,
                    "lore": 0,
                    "music": 0,
                    "development": 0
                }
            }
            
            return stats
            
        except Exception as exc:
            logger.error(
                "Failed to get knowledge stats",
                error=str(exc),
                exc_info=True
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"Failed to get knowledge stats: {str(exc)}"
            )