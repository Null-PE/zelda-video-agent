#!/usr/bin/env python3
"""
加载塞尔达传说知识库数据
"""

import asyncio
import json
from pathlib import Path
from typing import List, Dict, Any
import sys

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.utils.logger import logger
from src.knowledge.knowledge_base import get_knowledge_base


# 示例知识数据
SAMPLE_KNOWLEDGE_DATA = [
    {
        "title": "塞尔达传说：旷野之息",
        "content": """
《塞尔达传说：旷野之息》是任天堂于2017年发行的动作冒险游戏，是塞尔达传说系列的第19部作品。

游戏特点：
1. 开放世界设计：玩家可以自由探索海拉鲁大陆的任何地方
2. 物理引擎：游戏中的物体遵循真实的物理规律
3. 化学引擎：火、水、风、电等元素可以相互作用
4. 希卡石板：提供磁力、制冰、时间停止、炸弹等能力

主要角色：
- 林克：游戏主角，从百年沉睡中苏醒的勇者
- 塞尔达：海拉鲁王国的公主，拥有封印之力
- 盖侬：灾厄盖侬，被封印在城堡的最终BOSS

游戏机制：
- 耐力系统：奔跑、攀爬、游泳、滑翔消耗耐力
- 武器耐久度：武器使用后会损坏
- 烹饪系统：可以制作各种食物和药剂
- 天气系统：天气会影响游戏玩法
""",
        "game": "breath_of_the_wild",
        "doc_type": "game_overview",
        "metadata": {
            "release_year": 2017,
            "platforms": ["Nintendo Switch", "Wii U"],
            "developer": "Nintendo EPD"
        }
    },
    {
        "title": "希卡石板能力",
        "content": """
希卡石板是《旷野之息》中的关键道具，提供多种能力帮助林克探索世界：

1. 磁力抓取器（Magnesis）
   - 功能：控制金属物体
   - 用途：解谜、移动金属物体、攻击敌人

2. 静止器（Stasis）
   - 功能：暂停物体的时间
   - 用途：解谜、攻击、移动重物

3. 制冰器（Cryonis）
   - 功能：在水面制造冰柱
   - 用途：渡河、攀爬、解谜

4. 炸弹（Bomb）
   - 功能：生成圆形或方形炸弹
   - 用途：攻击、炸开岩石、解谜

5. 相机（Camera）
   - 功能：拍摄照片
   - 用途：图鉴收集、解谜

6. 大师摩托 Zero（Master Cycle Zero）
   - DLC新增：可召唤的摩托车
   - 用途：快速移动、探索
""",
        "game": "breath_of_the_wild",
        "doc_type": "game_mechanic",
        "metadata": {
            "category": "abilities",
            "unlock_condition": "完成初始神庙"
        }
    },
    {
        "title": "四神兽",
        "content": """
四神兽是《旷野之息》中的巨大机械生物，被灾厄盖侬控制：

1. 瓦·露塔（水之神兽）
   - 地点：卓拉领地
   - 能力：操纵水流
   - 神兽技能：米法的祈福（自动复活）

2. 瓦·鲁达尼亚（风之神兽）
   - 地点：利特村
   - 能力：制造上升气流
   - 神兽技能：力巴尔的勇猛（原地起飞）

3. 瓦·娜波力斯（火之神兽）
   - 地点：鼓隆城
   - 能力：发射激光
   - 神兽技能：达尔克尔的守护（产生防护罩）

4. 瓦·梅德（雷之神兽）
   - 地点：格鲁德小镇
   - 能力：释放雷电
   - 神兽技能：乌尔波扎的愤怒（范围雷电攻击）
""",
        "game": "breath_of_the_wild",
        "doc_type": "story_element",
        "metadata": {
            "category": "divine_beasts",
            "importance": "main_story"
        }
    },
    {
        "title": "塞尔达传说时间线",
        "content": """
塞尔达传说系列的时间线分为三个分支：

1. 勇者失败的时间线（Fall of the Hero）
   - 《塞尔达传说》
   - 《林克的冒险》
   - 《众神的三角力量》
   - 《织梦岛》
   - 《不可思议的果实》
   - 《神秘果实》
   - 《四人之剑》
   - 《缩小帽》

2. 勇者胜利的时间线（Child Timeline）
   - 《时之笛》
   - 《梅祖拉的假面》
   - 《黄昏公主》
   - 《四人之剑+》
   - 《黄昏公主 HD》

3. 勇者消失的时间线（Adult Timeline）
   - 《时之笛》
   - 《风之杖》
   - 《幻影沙漏》
   - 《大地的汽笛》
   - 《风之杖 HD》

4. 统一时间线（Unified Timeline）
   - 《天空之剑》
   - 《旷野之息》
   - 《王国之泪》
""",
        "game": "all",
        "doc_type": "lore",
        "metadata": {
            "category": "timeline",
            "source": "官方设定集"
        }
    }
]


async def load_sample_data():
    """加载示例数据到知识库"""
    logger.info("开始加载知识库数据")
    
    try:
        # 获取知识库实例
        knowledge_base = get_knowledge_base()
        
        # 加载数据
        for doc_data in SAMPLE_KNOWLEDGE_DATA:
            await knowledge_base.add_document(
                title=doc_data["title"],
                content=doc_data["content"],
                game=doc_data["game"],
                doc_type=doc_data["doc_type"],
                metadata=doc_data.get("metadata", {})
            )
        
        logger.info(f"成功加载 {len(SAMPLE_KNOWLEDGE_DATA)} 个文档到知识库")
        
        # 获取统计信息
        stats = await knowledge_base.get_stats()
        logger.info(f"知识库统计: {stats}")
        
    except Exception as e:
        logger.error(f"加载知识库数据失败: {e}", exc_info=True)
        raise


async def create_sample_files():
    """创建示例数据文件"""
    data_dir = project_root / "data" / "raw"
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建游戏概述文件
    games_file = data_dir / "games.json"
    games_data = [
        {
            "id": "breath_of_the_wild",
            "name": "塞尔达传说：旷野之息",
            "release_year": 2017,
            "platforms": ["Nintendo Switch", "Wii U"],
            "description": "开放世界动作冒险游戏"
        },
        {
            "id": "tears_of_the_kingdom",
            "name": "塞尔达传说：王国之泪",
            "release_year": 2023,
            "platforms": ["Nintendo Switch"],
            "description": "旷野之息的续作，新增天空和地底探索"
        }
    ]
    
    with open(games_file, "w", encoding="utf-8") as f:
        json.dump(games_data, f, ensure_ascii=False, indent=2)
    
    logger.info(f"创建示例文件: {games_file}")
    
    # 创建角色数据文件
    characters_file = data_dir / "characters.json"
    characters_data = [
        {
            "name": "林克",
            "game": "breath_of_the_wild",
            "role": "主角",
            "description": "从百年沉睡中苏醒的勇者",
            "abilities": ["大师之剑", "希卡石板", "弓箭"]
        },
        {
            "name": "塞尔达",
            "game": "breath_of_the_wild",
            "role": "公主",
            "description": "海拉鲁王国的公主，拥有封印之力",
            "abilities": ["封印之力", "古代知识"]
        }
    ]
    
    with open(characters_file, "w", encoding="utf-8") as f:
        json.dump(characters_data, f, ensure_ascii=False, indent=2)
    
    logger.info(f"创建示例文件: {characters_file}")


async def main():
    """主函数"""
    logger.info("=== 塞尔达知识库数据加载程序 ===")
    
    try:
        # 创建示例文件
        await create_sample_files()
        
        # 加载数据到知识库
        await load_sample_data()
        
        logger.info("✅ 知识库数据加载完成")
        
    except Exception as e:
        logger.error(f"❌ 程序执行失败: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())