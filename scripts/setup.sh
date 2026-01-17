#!/bin/bash

# 塞尔达视频文案Agent项目设置脚本

set -e

echo "🚀 开始设置塞尔达视频文案Agent项目..."

# 检查Python版本
echo "🔍 检查Python版本..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
if [[ $python_version != 3.10* && $python_version != 3.11* && $python_version != 3.12* ]]; then
    echo "❌ 需要Python 3.10或更高版本，当前版本: $python_version"
    exit 1
fi
echo "✅ Python版本: $python_version"

# 检查是否安装了poetry
echo "🔍 检查Poetry..."
if ! command -v poetry &> /dev/null; then
    echo "📦 安装Poetry..."
    curl -sSL https://install.python-poetry.org | python3 -
    export PATH="$HOME/.local/bin:$PATH"
fi
echo "✅ Poetry已安装"

# 安装依赖
echo "📦 安装项目依赖..."
poetry install

# 创建环境变量文件
echo "⚙️ 创建环境变量文件..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "📝 请编辑 .env 文件，填入必要的配置信息"
    echo "   特别是 OPENAI_API_KEY 和数据库连接信息"
else
    echo "✅ .env 文件已存在"
fi

# 创建必要的目录
echo "📁 创建项目目录..."
mkdir -p data/{raw,processed,uploads,chroma_db}
mkdir -p logs

# 设置数据库（如果使用Docker）
if [ "$1" = "--docker" ]; then
    echo "🐳 使用Docker Compose启动服务..."
    docker-compose up -d
    
    echo "⏳ 等待服务启动..."
    sleep 10
fi

# 初始化知识库数据
echo "📚 初始化知识库数据..."
if [ -f "scripts/load_knowledge_data.py" ]; then
    echo "📥 加载知识库数据..."
    poetry run python scripts/load_knowledge_data.py
else
    echo "📝 知识库数据加载脚本不存在，跳过"
fi

# 运行数据库迁移
echo "🗄️ 运行数据库迁移..."
if [ -f "alembic.ini" ]; then
    poetry run alembic upgrade head
else
    echo "📝 Alembic配置文件不存在，跳过"
fi

# 运行测试
echo "🧪 运行测试..."
poetry run pytest tests/unit/ -v

echo ""
echo "🎉 项目设置完成！"
echo ""
echo "接下来可以："
echo "1. 编辑 .env 文件配置API密钥和数据库"
echo "2. 运行开发服务器: poetry run python src/main.py"
echo "3. 访问API文档: http://localhost:8000/docs"
echo "4. 加载更多知识库数据: poetry run python scripts/load_knowledge_data.py"
echo ""
echo "📚 详细文档请参考:"
echo "   - DESIGN.md - 项目设计文档"
echo "   - TECHNICAL_IMPLEMENTATION.md - 技术实现细节"
echo "   - README.md - 使用指南"
echo ""

if [ "$1" = "--docker" ]; then
    echo "🐳 Docker服务状态:"
    docker-compose ps
fi