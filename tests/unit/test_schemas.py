import pytest
from datetime import datetime
from src.models.schemas import (
    ScriptRequest,
    VideoIdea,
    ScriptStructure,
    ScriptResponse,
    VideoType,
    GameTitle,
    ScriptStyle
)


def test_script_request_valid():
    """测试有效的文案请求"""
    request = ScriptRequest(
        topic="旷野之息新手指南",
        game=GameTitle.BREATH_OF_THE_WILD,
        video_type=VideoType.TUTORIAL,
        duration=10,
        style=ScriptStyle.CASUAL,
        target_audience="new_players",
        language="zh-CN"
    )
    
    assert request.topic == "旷野之息新手指南"
    assert request.game == GameTitle.BREATH_OF_THE_WILD
    assert request.video_type == VideoType.TUTORIAL
    assert request.duration == 10
    assert request.style == ScriptStyle.CASUAL
    assert request.language == "zh-CN"


def test_script_request_invalid_duration():
    """测试无效的视频时长"""
    with pytest.raises(ValueError):
        ScriptRequest(
            topic="测试",
            game=GameTitle.BREATH_OF_THE_WILD,
            video_type=VideoType.TUTORIAL,
            duration=0,  # 无效时长
            style=ScriptStyle.CASUAL
        )
    
    with pytest.raises(ValueError):
        ScriptRequest(
            topic="测试",
            game=GameTitle.BREATH_OF_THE_WILD,
            video_type=VideoType.TUTORIAL,
            duration=61,  # 超过最大时长
            style=ScriptStyle.CASUAL
        )


def test_video_idea():
    """测试视频创意模型"""
    idea = VideoIdea(
        title="旷野之息隐藏技巧",
        core_idea="分享10个新手不知道的游戏技巧",
        key_points=["技巧1", "技巧2", "技巧3"],
        target_audience="new_players",
        novelty_score=4.5,
        feasibility_score=4.0
    )
    
    assert idea.title == "旷野之息隐藏技巧"
    assert len(idea.key_points) == 3
    assert 1 <= idea.novelty_score <= 5
    assert 1 <= idea.feasibility_score <= 5


def test_script_structure():
    """测试文案结构模型"""
    structure = ScriptStructure(
        title="测试视频",
        hook="吸引人的开场",
        introduction="视频介绍",
        main_points=[
            {"title": "第一点", "content": "内容1", "duration": 2.0},
            {"title": "第二点", "content": "内容2", "duration": 3.0}
        ],
        climax="高潮部分",
        conclusion="总结",
        cta="关注点赞",
        timing={"introduction": 1.0, "main": 5.0, "conclusion": 1.0}
    )
    
    assert structure.title == "测试视频"
    assert len(structure.main_points) == 2
    assert "introduction" in structure.timing


def test_script_response():
    """测试文案响应模型"""
    structure = ScriptStructure(
        title="测试视频",
        hook="开场",
        introduction="介绍",
        main_points=[],
        climax="高潮",
        conclusion="总结",
        cta="行动号召",
        timing={}
    )
    
    response = ScriptResponse(
        script_id="test_123",
        title="测试视频",
        content="完整文案内容",
        structure=structure,
        metadata={
            "generation_time": 15.5,
            "model_used": "gpt-4",
            "knowledge_sources": ["source1", "source2"]
        }
    )
    
    assert response.script_id == "test_123"
    assert isinstance(response.created_at, datetime)
    assert response.metadata["generation_time"] == 15.5


def test_enum_values():
    """测试枚举值"""
    assert VideoType.REVIEW.value == "review"
    assert VideoType.TUTORIAL.value == "tutorial"
    assert VideoType.ANALYSIS.value == "analysis"
    
    assert GameTitle.BREATH_OF_THE_WILD.value == "breath_of_the_wild"
    assert GameTitle.TEARS_OF_THE_KINGDOM.value == "tears_of_the_kingdom"
    assert GameTitle.ALL.value == "all"
    
    assert ScriptStyle.PROFESSIONAL.value == "professional"
    assert ScriptStyle.CASUAL.value == "casual"
    assert ScriptStyle.ANALYTICAL.value == "analytical"


def test_script_request_validation():
    """测试文案请求验证"""
    # 测试最小长度
    with pytest.raises(ValueError):
        ScriptRequest(
            topic="ab",  # 太短
            game=GameTitle.BREATH_OF_THE_WILD,
            video_type=VideoType.TUTORIAL,
            duration=5,
            style=ScriptStyle.CASUAL
        )
    
    # 测试正常长度
    request = ScriptRequest(
        topic="正常长度的主题",
        game=GameTitle.BREATH_OF_THE_WILD,
        video_type=VideoType.TUTORIAL,
        duration=5,
        style=ScriptStyle.CASUAL
    )
    assert len(request.topic) >= 3


@pytest.mark.parametrize("duration,expected", [
    (1, 1),  # 最小边界
    (30, 30),  # 中间值
    (60, 60),  # 最大边界
])
def test_duration_boundaries(duration, expected):
    """测试时长边界值"""
    request = ScriptRequest(
        topic="测试边界",
        game=GameTitle.BREATH_OF_THE_WILD,
        video_type=VideoType.TUTORIAL,
        duration=duration,
        style=ScriptStyle.CASUAL
    )
    assert request.duration == expected


def test_video_idea_score_validation():
    """测试视频创意评分验证"""
    # 测试有效评分
    idea = VideoIdea(
        title="测试",
        core_idea="核心",
        key_points=["点1"],
        target_audience="所有人",
        novelty_score=3.0,
        feasibility_score=2.5
    )
    assert 1 <= idea.novelty_score <= 5
    assert 1 <= idea.feasibility_score <= 5
    
    # 测试无效评分
    with pytest.raises(ValueError):
        VideoIdea(
            title="测试",
            core_idea="核心",
            key_points=["点1"],
            target_audience="所有人",
            novelty_score=0.5,  # 低于最小值
            feasibility_score=3.0
        )
    
    with pytest.raises(ValueError):
        VideoIdea(
            title="测试",
            core_idea="核心",
            key_points=["点1"],
            target_audience="所有人",
            novelty_score=3.0,
            feasibility_score=5.5  # 高于最大值
        )