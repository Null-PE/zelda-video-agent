from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime


class VideoType(str, Enum):
    """视频类型枚举"""
    REVIEW = "review"  # 评测
    TUTORIAL = "tutorial"  # 教程
    ANALYSIS = "analysis"  # 解析
    EASTER_EGG = "easter_egg"  # 彩蛋
    CULTURE = "culture"  # 文化分析
    COMPARISON = "comparison"  # 对比


class GameTitle(str, Enum):
    """塞尔达传说游戏标题枚举"""
    BREATH_OF_THE_WILD = "breath_of_the_wild"
    TEARS_OF_THE_KINGDOM = "tears_of_the_kingdom"
    OCARINA_OF_TIME = "ocarina_of_time"
    MAJORAS_MASK = "majoras_mask"
    TWILIGHT_PRINCESS = "twilight_princess"
    SKYWARD_SWORD = "skyward_sword"
    WIND_WAKER = "wind_waker"
    ALL = "all"  # 所有作品


class ScriptStyle(str, Enum):
    """文案风格枚举"""
    PROFESSIONAL = "professional"  # 专业评测风
    CASUAL = "casual"  # 轻松幽默风
    DRAMATIC = "dramatic"  # 戏剧化风格
    ANALYTICAL = "analytical"  # 深度分析风
    STORYTELLING = "storytelling"  # 叙事风格


class ScriptRequest(BaseModel):
    """文案生成请求"""
    topic: str = Field(..., description="视频主题", min_length=3, max_length=200)
    game: GameTitle = Field(..., description="游戏作品")
    video_type: VideoType = Field(..., description="视频类型")
    duration: int = Field(..., description="视频时长（分钟）", ge=1, le=60)
    style: ScriptStyle = Field(default=ScriptStyle.CASUAL, description="文案风格")
    target_audience: Optional[str] = Field(None, description="目标受众")
    language: str = Field(default="zh-CN", description="语言")
    additional_requirements: Optional[str] = Field(None, description="额外要求")
    
    @validator("duration")
    def validate_duration(cls, v):
        if v < 1:
            raise ValueError("视频时长必须至少1分钟")
        if v > 60:
            raise ValueError("视频时长不能超过60分钟")
        return v


class VideoIdea(BaseModel):
    """视频创意"""
    title: str = Field(..., description="创意标题")
    core_idea: str = Field(..., description="核心观点")
    key_points: List[str] = Field(..., description="关键点")
    target_audience: str = Field(..., description="目标受众")
    novelty_score: float = Field(..., description="新颖度评分", ge=1, le=5)
    feasibility_score: float = Field(..., description="可行性评分", ge=1, le=5)


class ScriptStructure(BaseModel):
    """文案结构"""
    title: str = Field(..., description="视频标题")
    hook: str = Field(..., description="开场钩子")
    introduction: str = Field(..., description="引入部分")
    main_points: List[Dict[str, Any]] = Field(..., description="主要内容点")
    climax: str = Field(..., description="高潮部分")
    conclusion: str = Field(..., description="结论")
    cta: str = Field(..., description="行动号召")
    timing: Dict[str, float] = Field(..., description="时间分配")


class ScriptPoint(BaseModel):
    """文案内容点"""
    title: str = Field(..., description="段落标题")
    content: str = Field(..., description="内容")
    duration: float = Field(..., description="时长（分钟）")
    key_points: List[str] = Field(..., description="关键点")
    transition: str = Field(..., description="过渡语句")


class KnowledgeResult(BaseModel):
    """知识检索结果"""
    content: str = Field(..., description="知识内容")
    sources: List[Dict[str, Any]] = Field(..., description="来源信息")
    relevance_scores: List[float] = Field(..., description="相关性分数")


class ScriptResponse(BaseModel):
    """文案生成响应"""
    script_id: str = Field(..., description="文案ID")
    title: str = Field(..., description="视频标题")
    content: str = Field(..., description="完整文案内容")
    structure: ScriptStructure = Field(..., description="文案结构")
    metadata: Dict[str, Any] = Field(..., description="元数据")
    created_at: datetime = Field(default_factory=datetime.now, description="创建时间")


class BatchRequest(BaseModel):
    """批量请求"""
    requests: List[ScriptRequest] = Field(..., description="批量请求列表")
    parallel: bool = Field(default=True, description="是否并行处理")


class BatchResponse(BaseModel):
    """批量响应"""
    results: List[ScriptResponse] = Field(..., description="结果列表")
    total_time: float = Field(..., description="总耗时（秒）")
    success_count: int = Field(..., description="成功数量")
    failed_count: int = Field(..., description="失败数量")


class ErrorResponse(BaseModel):
    """错误响应"""
    error: str = Field(..., description="错误类型")
    detail: str = Field(..., description="错误详情")
    request_id: Optional[str] = Field(None, description="请求ID")


class User(BaseModel):
    """用户模型"""
    id: str = Field(..., description="用户ID")
    email: str = Field(..., description="邮箱")
    username: Optional[str] = Field(None, description="用户名")
    created_at: datetime = Field(..., description="创建时间")
    subscription_tier: Optional[str] = Field(None, description="订阅等级")


class ScriptMetadata(BaseModel):
    """文案元数据"""
    generation_time: float = Field(..., description="生成时间（秒）")
    model_used: str = Field(..., description="使用的模型")
    knowledge_sources: List[str] = Field(..., description="知识来源")
    token_count: Optional[int] = Field(None, description="token数量")
    cost_estimate: Optional[float] = Field(None, description="成本估算")


class AnalyticsData(BaseModel):
    """分析数据"""
    script_id: str = Field(..., description="文案ID")
    views: Optional[int] = Field(None, description="观看次数")
    likes: Optional[int] = Field(None, description="点赞数")
    comments: Optional[int] = Field(None, description="评论数")
    engagement_rate: Optional[float] = Field(None, description="互动率")
    generated_at: datetime = Field(..., description="生成时间")