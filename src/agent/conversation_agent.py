"""
对话代理核心逻辑
实现与OpenAI API的交互和响应处理
"""

import os
import json
import logging
from typing import Optional, Dict, Any
from openai import OpenAI
from dotenv import load_dotenv

from src.agent.system_prompts import SystemPrompts
from src.models.response_models import AgentResponse
from src.utils.formatter import ResponseFormatter

# 加载环境变量
load_dotenv()

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ConversationAgent:
    """对话代理类"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        """
        初始化对话代理
        
        Args:
            api_key: OpenAI API密钥
            model: 使用的模型名称
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API密钥未设置，请在.env文件中设置OPENAI_API_KEY")
        
        self.model = model
        self.client = OpenAI(api_key=self.api_key)
        self.conversation_history = []
        
    def add_to_history(self, role: str, content: str):
        """
        添加对话历史
        
        Args:
            role: 角色 (user/assistant)
            content: 内容
        """
        self.conversation_history.append({"role": role, "content": content})
        
        # 保持历史记录在合理范围内（最多20条）
        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history = []
    
    def get_response(self, user_input: str, topic: str = "general") -> Optional[AgentResponse]:
        """
        获取代理响应
        
        Args:
            user_input: 用户输入
            topic: 对话主题
            
        Returns:
            AgentResponse对象或None
        """
        try:
            # 构建消息列表
            messages = [
                {"role": "system", "content": SystemPrompts.CONVERSATION_AGENT_PROMPT},
                {"role": "user", "content": f"Topic: {topic}\nUser input: {user_input}"}
            ]
            
            # 添加对话历史
            if self.conversation_history:
                messages.extend(self.conversation_history)
            
            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1500,
                response_format={"type": "json_object"}
            )
            
            # 获取响应内容
            response_content = response.choices[0].message.content
            
            # 解析JSON响应
            agent_response = ResponseFormatter.parse_json_response(response_content)
            
            if agent_response:
                # 添加到历史记录
                self.add_to_history("user", user_input)
                self.add_to_history("assistant", response_content)
                
                logger.info("成功获取代理响应")
                return agent_response
            else:
                logger.error("解析响应失败")
                return None
                
        except Exception as e:
            logger.error(f"获取代理响应时出错: {e}")
            return None
    
    def get_topic_suggestions(self) -> str:
        """
        获取主题建议
        
        Returns:
            主题建议文本
        """
        return SystemPrompts.TOPIC_SELECTION_PROMPT
    
    def format_response(self, response: AgentResponse, format_type: str = "detailed") -> str:
        """
        格式化响应
        
        Args:
            response: AgentResponse对象
            format_type: 格式化类型 (detailed/compact/json/html)
            
        Returns:
            格式化后的文本
        """
        if format_type == "detailed":
            return ResponseFormatter.format_agent_response(response)
        elif format_type == "compact":
            return ResponseFormatter.format_compact_response(response)
        elif format_type == "json":
            return ResponseFormatter.format_json_response(response)
        elif format_type == "html":
            return ResponseFormatter.format_html_response(response)
        else:
            return ResponseFormatter.format_agent_response(response)
    
    def get_error_response(self, error_message: str) -> AgentResponse:
        """
        获取错误响应
        
        Args:
            error_message: 错误信息
            
        Returns:
            错误响应对象
        """
        from src.models.response_models import TeachingFeedback, ConversationExample, BotResponse
        
        # 创建默认的错误响应
        feedback = TeachingFeedback(
            grammar_analysis="Unable to analyze due to technical issues.",
            vocabulary_suggestions="Please try again with a different input.",
            improvement_tips="Check your internet connection and try again.",
            overall_rating="需要改进"
        )
        
        examples = [
            ConversationExample(
                example="Could you please repeat that?",
                context="Asking for clarification",
                difficulty="初级"
            ),
            ConversationExample(
                example="I didn't quite catch what you said.",
                context="Politely asking someone to repeat",
                difficulty="中级"
            ),
            ConversationExample(
                example="Would you mind rephrasing that for me?",
                context="Formal request for clarification",
                difficulty="高级"
            )
        ]
        
        bot_reply = BotResponse(
            reply="I'm having some technical difficulties. Could you try again?",
            tone="友好",
            follow_up_question="Would you like to try a different topic?"
        )
        
        return AgentResponse(
            teaching_feedback=feedback,
            conversation_examples=examples,
            bot_response=bot_reply
        )
