# 技术实现细节

## 核心模块详细设计

### 1. Agent Orchestrator（代理协调器）

#### 职责
- 协调各个模块的工作流程
- 处理用户请求和返回结果
- 错误处理和重试机制
- 流程状态管理

#### 类设计
```python
class ZeldaVideoAgent:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.creative_gen = CreativeGenerator()
        self.structure_planner = StructurePlanner()
        self.content_gen = ContentGenerator()
        self.knowledge_retriever = KnowledgeRetriever()
        self.style_optimizer = StyleOptimizer()
        
    async def generate_script(self, request: ScriptRequest) -> ScriptResponse:
        """完整文案生成流程"""
        # 1. 创意生成
        ideas = await self.creative_gen.generate_ideas(request)
        
        # 2. 知识检索
        knowledge = await self.knowledge_retriever.retrieve(
            request.topic, request.game
        )
        
        # 3. 结构规划
        structure = await self.structure_planner.plan_structure(
            request.selected_idea, request.duration
        )
        
        # 4. 内容生成
        content = await self.content_gen.generate_content(
            structure, knowledge, request.style
        )
        
        # 5. 风格优化
        final_script = await self.style_optimizer.optimize(
            content, request.style_preferences
        )
        
        return ScriptResponse(
            script=final_script,
            metadata={
                "ideas": ideas,
                "structure": structure,
                "knowledge_sources": knowledge.sources
            }
        )
```

### 2. Creative Generator（创意生成模块）

#### 功能
- 基于主题生成多个视频创意
- 评估创意的可行性和新颖度
- 提供创意改进建议

#### 提示工程模板
```python
CREATIVE_GENERATION_PROMPT = """
你是一个塞尔达传说游戏视频创作专家。请基于以下要求生成视频创意：

主题：{topic}
游戏：{game}
视频类型：{video_type}
目标受众：{target_audience}
视频时长：{duration}分钟

请生成3-5个视频创意，每个创意包含：
1. 创意标题（吸引眼球）
2. 核心观点（一句话总结）
3. 内容亮点（3-5个关键点）
4. 目标观众（谁会喜欢这个视频）
5. 新颖度评分（1-5分）

创意要求：
- 结合塞尔达传说的独特元素
- 考虑视频制作的可行性
- 确保内容有深度和趣味性
- 避免常见的陈词滥调

请以JSON格式返回结果。
"""
```

### 3. Structure Planner（结构规划模块）

#### 功能
- 将创意转化为详细的文案结构
- 分配各部分的时间比例
- 确保逻辑连贯和节奏合理

#### 结构模板
```python
class ScriptStructure:
    def __init__(self):
        self.title: str
        self.hook: str  # 开场钩子
        self.introduction: str  # 引入部分
        self.main_points: List[ScriptPoint]  # 主要内容点
        self.climax: str  # 高潮部分
        self.conclusion: str  # 结论
        self.cta: str  # 行动号召
        self.timing: Dict[str, float]  # 时间分配
        
class ScriptPoint:
    def __init__(self):
        self.title: str
        self.content: str
        self.duration: float  # 分钟
        self.key_points: List[str]
        self.transition: str  # 过渡语句
```

### 4. Content Generator（内容生成模块）

#### 功能
- 基于结构和知识生成详细文案
- 整合游戏知识和引用
- 确保内容准确性和连贯性

#### 工作流程
1. **分段生成**：按结构分段生成内容
2. **知识整合**：在适当位置插入游戏知识
3. **连贯性检查**：确保段落间过渡自然
4. **质量验证**：检查内容准确性和完整性

### 5. Knowledge Retriever（知识检索模块）

#### RAG系统设计
```python
class ZeldaKnowledgeRetriever:
    def __init__(self):
        self.vector_store = ChromaDB()
        self.embedding_model = OpenAIEmbeddings()
        self.retriever = self._setup_retriever()
        
    def _setup_retriever(self):
        """设置RAG检索器"""
        return self.vector_store.as_retriever(
            search_type="mmr",  # 最大边际相关性
            search_kwargs={
                "k": 5,  # 返回5个最相关文档
                "fetch_k": 20,  # 初始获取20个文档
                "lambda_mult": 0.5  # 多样性参数
            }
        )
    
    async def retrieve(self, query: str, game: str = None) -> KnowledgeResult:
        """检索相关知识"""
        # 增强查询
        enhanced_query = self._enhance_query(query, game)
        
        # 执行检索
        docs = await self.retriever.aget_relevant_documents(enhanced_query)
        
        # 处理结果
        return KnowledgeResult(
            content=self._summarize_docs(docs),
            sources=[doc.metadata for doc in docs],
            relevance_scores=[doc.score for doc in docs]
        )
```

## API接口设计

### 1. 文案生成接口

#### 请求
```http
POST /api/v1/scripts/generate
Content-Type: application/json

{
  "topic": "旷野之息新手入门指南",
  "game": "breath_of_the_wild",
  "video_type": "tutorial",
  "duration": 10,
  "style": "casual",
  "target_audience": "new_players",
  "language": "zh-CN"
}
```

#### 响应
```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "script_id": "script_12345",
  "title": "《塞尔达传说：旷野之息》新手完全指南",
  "content": "完整文案内容...",
  "structure": {
    "sections": [...],
    "timing": {...}
  },
  "metadata": {
    "generation_time": 15.2,
    "model_used": "gpt-4",
    "knowledge_sources": [...]
  }
}
```

### 2. 创意生成接口

#### 请求
```http
POST /api/v1/ideas/generate
Content-Type: application/json

{
  "topic": "塞尔达传说时间线解析",
  "game": "all",
  "video_type": "analysis",
  "count": 3
}
```

### 3. 知识查询接口

#### 请求
```http
GET /api/v1/knowledge/query?q=希卡石板&game=breath_of_the_wild&limit=5
```

## 数据库设计

### 1. 用户和脚本表
```sql
-- 用户表
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    username VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    subscription_tier VARCHAR(50)
);

-- 脚本表
CREATE TABLE scripts (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    title VARCHAR(500),
    content TEXT,
    topic VARCHAR(200),
    game VARCHAR(100),
    video_type VARCHAR(50),
    style VARCHAR(50),
    duration INTEGER,
    status VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 脚本版本表
CREATE TABLE script_versions (
    id UUID PRIMARY KEY,
    script_id UUID REFERENCES scripts(id),
    version_number INTEGER,
    content TEXT,
    changes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 2. 知识库表
```sql
-- 知识文档表
CREATE TABLE knowledge_documents (
    id UUID PRIMARY KEY,
    title VARCHAR(500),
    content TEXT,
    game VARCHAR(100),
    doc_type VARCHAR(50),
    source_url VARCHAR(1000),
    embedding_vector VECTOR(1536),
    metadata JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建向量索引
CREATE INDEX ON knowledge_documents 
USING ivfflat (embedding_vector vector_cosine_ops);
```

## 配置管理

### 环境配置
```python
# config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # API配置
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False
    
    # 数据库配置
    database_url: str
    redis_url: str
    
    # LLM配置
    openai_api_key: str
    openai_model: str = "gpt-4"
    embedding_model: str = "text-embedding-ada-002"
    
    # 向量数据库
    chroma_host: str = "localhost"
    chroma_port: int = 8001
    
    # 限流配置
    rate_limit_per_minute: int = 60
    
    class Config:
        env_file = ".env"
```

### 提示模板配置
```python
# prompts.py
PROMPT_TEMPLATES = {
    "creative_generation": {
        "system": "你是一个塞尔达传说游戏视频创作专家...",
        "user": "请基于以下要求生成视频创意...",
        "format": "json"
    },
    "structure_planning": {
        "system": "你是一个专业的视频文案结构规划师...",
        "user": "请为以下创意规划详细的文案结构...",
        "format": "json"
    },
    "content_generation": {
        "system": "你是一个塞尔达传说游戏内容专家...",
        "user": "请基于以下结构和知识生成完整文案...",
        "format": "markdown"
    }
}
```

## 错误处理设计

### 错误类型
```python
class ZeldaAgentError(Exception):
    """基础错误类"""
    pass

class LLMError(ZeldaAgentError):
    """LLM相关错误"""
    pass

class KnowledgeRetrievalError(ZeldaAgentError):
    """知识检索错误"""
    pass

class ValidationError(ZeldaAgentError):
    """输入验证错误"""
    pass

class RateLimitError(ZeldaAgentError):
    """限流错误"""
    pass
```

### 错误处理中间件
```python
@app.exception_handler(ZeldaAgentError)
async def zelda_agent_exception_handler(request: Request, exc: ZeldaAgentError):
    """统一错误处理"""
    if isinstance(exc, LLMError):
        status_code = 503
        detail = "AI服务暂时不可用，请稍后重试"
    elif isinstance(exc, RateLimitError):
        status_code = 429
        detail = "请求过于频繁，请稍后重试"
    else:
        status_code = 400
        detail = str(exc)
    
    return JSONResponse(
        status_code=status_code,
        content={
            "error": exc.__class__.__name__,
            "detail": detail,
            "request_id": request.state.request_id
        }
    )
```

## 性能优化策略

### 1. 缓存策略
```python
# 使用Redis缓存
from redis import Redis
from functools import lru_cache

class CachedKnowledgeRetriever:
    def __init__(self, retriever: KnowledgeRetriever, redis: Redis):
        self.retriever = retriever
        self.redis = redis
        self.ttl = 3600  # 1小时
        
    async def retrieve(self, query: str, game: str) -> KnowledgeResult:
        # 生成缓存键
        cache_key = f"knowledge:{game}:{hash(query)}"
        
        # 尝试从缓存获取
        cached = await self.redis.get(cache_key)
        if cached:
            return KnowledgeResult.parse_raw(cached)
        
        # 缓存未命中，执行检索
        result = await self.retriever.retrieve(query, game)
        
        # 存入缓存
        await self.redis.setex(
            cache_key,
            self.ttl,
            result.json()
        )
        
        return result
```

### 2. 异步处理
```python
# 使用Celery处理耗时任务
from celery import Celery

celery_app = Celery(
    "zelda_agent",
    broker=settings.redis_url,
    backend=settings.redis_url
)

@celery_app.task
def generate_script_async(script_request: dict):
    """异步生成文案"""
    agent = ZeldaVideoAgent()
    return agent.generate_script(script_request)
```

### 3. 批量处理优化
```python
class BatchProcessor:
    def __init__(self, agent: ZeldaVideoAgent, batch_size: int = 10):
        self.agent = agent
        self.batch_size = batch_size
        
    async def process_batch(self, requests: List[ScriptRequest]):
        """批量处理请求"""
        results = []
        
        # 分批处理
        for i in range(0, len(requests), self.batch_size):
            batch = requests[i:i + self.batch_size]
            
            # 并行处理每个请求
            batch_tasks = [
                self.agent.generate_script(req)
                for req in batch
            ]
            
            batch_results = await asyncio.gather(*batch_tasks)
            results.extend(batch_results)
            
        return results
```

## 监控和日志

### 日志配置
```python
import structlog

# 配置结构化日志
structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ],
    logger_factory=structlog.PrintLoggerFactory(),
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()
```

### 监控指标
```python
from prometheus_client import Counter, Histogram

# 定义监控指标
SCRIPT_GENERATION_COUNT = Counter(
    'zelda_agent_scripts_generated_total',
    'Total number of scripts generated'
)

GENERATION_DURATION = Histogram(
    'zelda_agent_generation_duration_seconds',
    'Time spent generating scripts',
    buckets=[0.1, 0.5, 1, 5, 10, 30]
)

LLM_CALL_COUNT = Counter(
    'zelda_agent_llm_calls_total',
    'Total number of LLM API calls'
)
```

## 部署配置

### Docker配置
```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 运行应用
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Docker Compose配置
```yaml
# docker-compose.yml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/zelda_agent
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
      - chromadb
  
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=zelda_agent
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  redis:
    image: redis:7-alpine
  
  chromadb:
    image: chromadb/chroma:latest
    ports:
      - "8001:8000"
  
  celery:
    build: .
    command: celery -A src.tasks.celery_app worker --loglevel=info
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/zelda_agent
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis

volumes:
  postgres_data:
```

## 测试策略

### 单元测试
```python
# test_agent.py
import pytest
from src.core.agent import ZeldaVideoAgent

@pytest.mark.asyncio
async def test_creative_generation():
    """测试创意生成功能"""
    agent = ZeldaVideoAgent()
    request = ScriptRequest(
        topic="塞尔达传说时间线",
        game="all",
        video_type="analysis"
    )
    
    ideas = await agent.creative_gen.generate_ideas(request)
    
    assert len(ideas) >= 3
    assert all(idea.title for idea in ideas)
    assert all(idea.core_idea for idea in ideas)
```

### 集成测试
```python
# test_integration.py
@pytest.mark.integration
async def test_full_generation_flow():
    """测试完整生成流程"""
    agent = ZeldaVideoAgent()
    request = ScriptRequest(
        topic="旷野之息新手攻略",
        game="breath_of_the_wild",
        duration=10
    )
    
    response = await agent.generate_script(request)
    
    assert response.script_id
    assert response.title
    assert len(response.content) > 100
    assert response.metadata.generation_time > 0
```

### 性能测试
```python
# test_performance.py
@pytest.mark.performance
async def test_generation_performance():
    """测试生成性能"""
    agent = ZeldaVideoAgent()
    request = ScriptRequest(
        topic="测试性能",
        game="breath_of_the_wild",
        duration=5
    )
    
    start_time = time.time()
    await agent.generate_script(request)
    end_time = time.time()
    
    assert end_time - start_time < 30  # 应在30秒内完成
```

---

*文档版本：v1.0*
*最后更新：2026年1月17日*