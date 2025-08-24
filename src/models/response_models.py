"""
响应数据模型
用于结构化处理ConversationAgent的返回内容
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class TeachingFeedback(BaseModel):
    """教学点评模型"""
    grammar_analysis: str = Field(..., description="语法分析")
    vocabulary_suggestions: str = Field(..., description="词汇建议")
    improvement_tips: str = Field(..., description="改进建议")
    overall_rating: str = Field(..., description="整体评价")


class ConversationExample(BaseModel):
    """对话例句模型"""
    example: str = Field(..., description="英语例句")
    context: str = Field(..., description="使用场景说明")
    difficulty: str = Field(..., description="难度级别")


class BotResponse(BaseModel):
    """Bot回复模型"""
    reply: str = Field(..., description="Bot的回复内容")
    tone: str = Field(..., description="语气风格")
    follow_up_question: Optional[str] = Field(None, description="后续问题")


class AgentResponse(BaseModel):
    """代理响应模型"""
    teaching_feedback: TeachingFeedback
    conversation_examples: List[ConversationExample] = Field(..., min_items=3, max_items=3)
    bot_response: BotResponse
    
    class Config:
        """配置"""
        json_schema_extra = {
            "example": {
                "teaching_feedback": {
                    "grammar_analysis": "Your grammar is mostly correct.",
                    "vocabulary_suggestions": "Consider using more advanced vocabulary.",
                    "improvement_tips": "Try to use more natural expressions.",
                    "overall_rating": "良好"
                },
                "conversation_examples": [
                    {
                        "example": "That's a great point!",
                        "context": "Agreeing with someone's opinion",
                        "difficulty": "初级"
                    },
                    {
                        "example": "I couldn't agree more with what you just said.",
                        "context": "Strongly agreeing with someone",
                        "difficulty": "中级"
                    },
                    {
                        "example": "You've hit the nail on the head there!",
                        "context": "Informal way to say someone is exactly right",
                        "difficulty": "高级"
                    }
                ],
                "bot_response": {
                    "reply": "I really enjoyed our conversation today!",
                    "tone": "友好",
                    "follow_up_question": "Would you like to practice another topic?"
                }
            }
        }
