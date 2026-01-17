# 塞尔达传说视频文案AI Agent

<!-- Badges will be added after GitHub repository setup -->
<!-- [![CI](https://github.com/YOUR_USERNAME/zelda-video-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/zelda-video-agent/actions/workflows/ci.yml) -->
<!-- [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) -->

一个专门用于创作塞尔达传说游戏相关视频文案的AI agent，能够生成高质量、有创意、符合游戏主题的视频脚本和文案内容。

## 功能特性

### 🎮 塞尔达专业知识
- 深度理解塞尔达传说系列游戏知识
- 涵盖从《时之笛》到《王国之泪》的全系列作品
- 准确的角色、剧情、游戏机制信息

### ✨ 智能创意生成
- 基于主题自动生成多个视频创意
- 创意新颖度评估和改进建议
- 目标受众分析和内容定位

### 📝 专业文案创作
- 完整的视频文案结构规划
- 风格化内容生成（专业/幽默/深度等）
- 时间分配和节奏控制

### 🔍 知识增强
- RAG（检索增强生成）系统
- 实时检索塞尔达相关知识
- 确保内容准确性和丰富性

### 🚀 高效工作流
- 30秒内生成完整文案
- 批量处理和系列规划
- 多版本生成和A/B测试

## 快速开始

### 环境要求
- Python 3.10+
- PostgreSQL 15+
- Redis 7+
- ChromaDB (向量数据库)

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/yourusername/zelda-video-agent.git
cd zelda-video-agent
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置环境变量**
```bash
cp .env.example .env
# 编辑.env文件，填入你的API密钥和数据库配置
```

4. **初始化数据库**
```bash
python scripts/setup_database.py
```

5. **加载知识库数据**
```bash
python scripts/load_knowledge_data.py
```

6. **启动服务**
```bash
uvicorn src.main:app --reload
```

### 使用示例

#### Python API
```python
from zelda_agent import ZeldaVideoAgent

agent = ZeldaVideoAgent()

# 生成视频文案
request = {
    "topic": "旷野之息新手入门指南",
    "game": "breath_of_the_wild",
    "video_type": "tutorial",
    "duration": 10,
    "style": "casual"
}

response = await agent.generate_script(request)
print(response.title)
print(response.content)
```

#### REST API
```bash
curl -X POST "http://localhost:8000/api/v1/scripts/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "塞尔达传说时间线解析",
    "game": "all",
    "video_type": "analysis",
    "duration": 15
  }'
```

#### Web界面
启动后访问：http://localhost:8000/docs (API文档)
或 http://localhost:3000 (Web界面，如果已部署)

## 项目结构

```
zelda-video-agent/
├── src/                    # 源代码
│   ├── api/               # API接口
│   ├── core/              # 核心业务逻辑
│   ├── knowledge/         # 知识库系统
│   ├── models/            # 数据模型
│   └── utils/             # 工具函数
├── data/                  # 数据文件
├── tests/                 # 测试代码
├── docs/                  # 文档
│   ├── development/       # 开发文档
│   │   ├── DESIGN.md      # 系统设计文档
│   │   ├── TECHNICAL_IMPLEMENTATION.md # 技术实现细节
│   │   └── PROJECT_SUMMARY.md # 项目总结
│   └── api.md            # API文档（待完善）
├── scripts/               # 工具脚本
└── config/                # 配置文件
```

## 技术栈

### 后端
- **FastAPI** - 高性能Web框架
- **SQLAlchemy** - ORM
- **Alembic** - 数据库迁移
- **Celery** - 异步任务队列
- **Redis** - 缓存和消息代理

### AI/ML
- **OpenAI GPT-4/Claude** - 大语言模型
- **LangChain** - LLM应用框架
- **ChromaDB** - 向量数据库
- **Sentence Transformers** - 文本嵌入

### 数据库
- **PostgreSQL** - 主数据库
- **ChromaDB** - 向量存储
- **Redis** - 缓存

### 开发工具
- **Poetry** - 依赖管理
- **Pytest** - 测试框架
- **Black/isort** - 代码格式化
- **Docker** - 容器化

## 配置说明

### 环境变量
```bash
# API配置
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=false

# 数据库
DATABASE_URL=postgresql://user:password@localhost/zelda_agent
REDIS_URL=redis://localhost:6379/0

# LLM服务
OPENAI_API_KEY=your_openai_key
OPENAI_MODEL=gpt-4
EMBEDDING_MODEL=text-embedding-ada-002

# 向量数据库
CHROMA_HOST=localhost
CHROMA_PORT=8001

# 安全
SECRET_KEY=your_secret_key
JWT_ALGORITHM=HS256
```

### 知识库配置
知识库数据位于 `data/` 目录：
- `data/raw/` - 原始数据文件
- `data/processed/` - 处理后的数据
- `data/knowledge_db/` - 向量数据库文件

## API文档

### 主要端点

#### 1. 文案生成
```
POST /api/v1/scripts/generate
```
生成完整的视频文案

#### 2. 创意生成
```
POST /api/v1/ideas/generate
```
生成视频创意方案

#### 3. 知识查询
```
GET /api/v1/knowledge/query
```
查询塞尔达相关知识

#### 4. 批量处理
```
POST /api/v1/batch/generate
```
批量生成多个文案

详细API文档请访问：http://localhost:8000/docs

## 开发指南

### 设置开发环境
```bash
# 1. 安装Poetry
curl -sSL https://install.python-poetry.org | python3 -

# 2. 安装依赖
poetry install

# 3. 激活虚拟环境
poetry shell

# 4. 安装预提交钩子
pre-commit install
```

### 运行测试
```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_agent.py

# 运行带覆盖率的测试
pytest --cov=src tests/

# 运行性能测试
pytest tests/performance/ -v
```

### 代码质量
```bash
# 代码格式化
black src/
isort src/

# 代码检查
flake8 src/
mypy src/

# 安全扫描
bandit -r src/
```

## 部署

### Docker部署
```bash
# 构建镜像
docker build -t zelda-video-agent .

# 运行容器
docker-compose up -d
```

### 生产环境部署
1. **配置Nginx反向代理**
2. **设置SSL证书**
3. **配置监控和日志**
4. **设置备份策略**

详细部署指南请参考 [DEPLOYMENT.md](docs/DEPLOYMENT.md)

## 贡献指南

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 文档

### 开发文档
- [开发文档索引](docs/development/README.md) - 开发流程和规范
- [系统设计文档](docs/development/DESIGN.md) - 完整系统架构和设计
- [技术实现细节](docs/development/TECHNICAL_IMPLEMENTATION.md) - 详细技术实现
- [项目总结](docs/development/PROJECT_SUMMARY.md) - 项目总结和下一步计划

### API文档
启动服务后访问：http://localhost:8000/docs

## 支持

- 问题反馈：[GitHub Issues](https://github.com/yourusername/zelda-video-agent/issues)
- 文档：[项目Wiki](https://github.com/yourusername/zelda-video-agent/wiki)
- 讨论：[Discord频道](https://discord.gg/your-discord)

## 致谢

- 感谢任天堂创造的塞尔达传说系列游戏
- 感谢所有塞尔达传说社区的贡献者
- 感谢开源社区提供的优秀工具和库

---

**注意**：本项目仅供学习和研究使用，生成的内容应遵守相关法律法规和平台政策。