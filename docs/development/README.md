# 开发文档

本目录包含塞尔达传说视频文案AI Agent项目的开发相关文档。

## 文档列表

### 核心设计文档
1. **[DESIGN.md](DESIGN.md)** - 系统设计文档
   - 项目概述和目标
   - 塞尔达游戏特点分析
   - 系统架构设计
   - 技术栈规划
   - 开发路线图
   - 风险评估

2. **[TECHNICAL_IMPLEMENTATION.md](TECHNICAL_IMPLEMENTATION.md)** - 技术实现细节
   - 核心模块详细设计
   - API接口规范
   - 数据库设计
   - 错误处理机制
   - 性能优化策略
   - 部署配置

3. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - 项目总结
   - 已完成工作汇总
   - 系统架构亮点
   - 下一步开发计划
   - 成功指标
   - 项目价值

## 开发流程

### 1. 环境设置
```bash
# 克隆项目
git clone <repository>
cd zelda-video-agent

# 设置开发环境
./scripts/setup.sh

# 配置环境变量
cp .env.example .env
# 编辑.env文件，填入必要的配置
```

### 2. 代码结构
```
src/
├── api/              # API接口层
│   ├── routers/      # 路由定义
│   └── dependencies/ # 依赖注入
├── core/             # 核心业务逻辑
│   ├── agent.py      # Agent协调器
│   ├── creative_generator.py  # 创意生成
│   ├── structure_planner.py   # 结构规划
│   ├── content_generator.py   # 内容生成
│   └── style_optimizer.py     # 风格优化
├── knowledge/        # 知识库系统
│   ├── knowledge_base.py      # 知识库管理
│   ├── rag_system.py          # RAG系统
│   ├── data_loader.py         # 数据加载
│   └── embeddings.py          # 嵌入模型
├── models/           # 数据模型
│   ├── schemas.py   # Pydantic模型
│   └── database.py  # 数据库模型
└── utils/           # 工具函数
    ├── config.py    # 配置管理
    ├── logger.py    # 日志系统
    └── helpers.py   # 辅助函数
```

### 3. 开发规范

#### 代码风格
- 使用Black进行代码格式化
- 使用isort进行导入排序
- 遵循PEP 8规范

```bash
# 代码格式化
black src/
isort src/

# 代码检查
flake8 src/
mypy src/
```

#### 测试
- 单元测试：测试单个函数或类
- 集成测试：测试模块间交互
- 性能测试：测试系统性能

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/unit/test_schemas.py

# 运行带覆盖率的测试
pytest --cov=src tests/
```

#### 提交规范
- 使用语义化提交信息
- 提交前运行测试
- 确保代码通过所有检查

### 4. API开发

#### 添加新端点
1. 在 `src/api/routers/` 创建新的路由文件
2. 在 `src/main.py` 中注册路由
3. 在 `src/models/schemas.py` 中定义请求/响应模型
4. 编写相应的测试

#### API文档
- 使用FastAPI自动生成OpenAPI文档
- 为每个端点添加详细的文档字符串
- 提供请求/响应示例

### 5. 知识库开发

#### 添加新知识
1. 准备数据文件（JSON、Markdown等格式）
2. 在 `scripts/load_knowledge_data.py` 中添加数据加载逻辑
3. 运行数据加载脚本

#### 知识结构
```json
{
  "title": "文档标题",
  "content": "文档内容",
  "game": "游戏标识",
  "doc_type": "文档类型",
  "metadata": {
    "category": "分类",
    "importance": "重要性",
    "source": "来源"
  }
}
```

### 6. 部署

#### 本地开发
```bash
# 启动开发服务器
poetry run python src/main.py

# 访问API文档
http://localhost:8000/docs
```

#### Docker部署
```bash
# 构建和启动服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f api
```

#### 生产部署
1. 配置环境变量
2. 设置数据库备份
3. 配置监控和告警
4. 设置SSL证书

## 常见问题

### 1. 依赖安装失败
- 确保使用正确的Python版本（3.10+）
- 检查网络连接
- 尝试使用国内镜像源

### 2. 数据库连接问题
- 检查数据库服务是否运行
- 验证连接字符串格式
- 检查防火墙设置

### 3. API密钥配置
- 确保在 `.env` 文件中正确配置API密钥
- 检查密钥是否有访问权限
- 验证配额是否充足

### 4. 知识库检索问题
- 检查ChromaDB服务状态
- 验证知识库数据是否加载
- 检查嵌入模型配置

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 实现功能并添加测试
4. 确保代码通过所有检查
5. 提交Pull Request

## 联系

- 项目维护者：[Your Name]
- 问题反馈：[GitHub Issues](https://github.com/yourusername/zelda-video-agent/issues)
- 讨论区：[Discord](https://discord.gg/your-discord)

---

*最后更新：2026年1月17日*