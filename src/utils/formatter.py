"""
格式化工具
用于美化和格式化ChatBot回复内容
"""

import json
from typing import Dict, Any, Optional
from src.models.response_models import AgentResponse


class ResponseFormatter:
    """响应格式化器"""
    
    @staticmethod
    def format_agent_response(response: AgentResponse) -> str:
        """
        格式化代理响应为美观的文本输出
        
        Args:
            response: 代理响应对象
            
        Returns:
            格式化后的文本
        """
        formatted_output = []
        
        # 添加分隔线
        formatted_output.append("=" * 60)
        formatted_output.append("🎓 教学点评")
        formatted_output.append("=" * 60)
        
        # 教学点评部分
        feedback = response.teaching_feedback
        formatted_output.append(f"📝 语法分析: {feedback.grammar_analysis}")
        formatted_output.append(f"📚 词汇建议: {feedback.vocabulary_suggestions}")
        formatted_output.append(f"💡 改进建议: {feedback.improvement_tips}")
        formatted_output.append(f"⭐ 整体评价: {feedback.overall_rating}")
        
        # 例句部分
        formatted_output.append("\n" + "=" * 60)
        formatted_output.append("💬 对话例句 (3个)")
        formatted_output.append("=" * 60)
        
        for i, example in enumerate(response.conversation_examples, 1):
            formatted_output.append(f"\n{i}. {example.example}")
            formatted_output.append(f"   场景: {example.context}")
            formatted_output.append(f"   难度: {example.difficulty}")
        
        # Bot回复部分
        formatted_output.append("\n" + "=" * 60)
        formatted_output.append("🤖 Bot回复")
        formatted_output.append("=" * 60)
        
        bot_reply = response.bot_response
        formatted_output.append(f"💭 回复: {bot_reply.reply}")
        formatted_output.append(f"🎭 语气: {bot_reply.tone}")
        
        if bot_reply.follow_up_question:
            formatted_output.append(f"❓ 后续问题: {bot_reply.follow_up_question}")
        
        formatted_output.append("=" * 60)
        
        return "\n".join(formatted_output)
    
    @staticmethod
    def format_json_response(response: AgentResponse) -> str:
        """
        格式化代理响应为JSON格式
        
        Args:
            response: 代理响应对象
            
        Returns:
            格式化的JSON字符串
        """
        return json.dumps(response.dict(), ensure_ascii=False, indent=2)
    
    @staticmethod
    def format_compact_response(response: AgentResponse) -> str:
        """
        格式化代理响应为紧凑格式
        
        Args:
            response: 代理响应对象
            
        Returns:
            紧凑格式的文本
        """
        formatted_output = []
        
        # 教学点评
        feedback = response.teaching_feedback
        formatted_output.append(f"📝 {feedback.grammar_analysis}")
        formatted_output.append(f"📚 {feedback.vocabulary_suggestions}")
        formatted_output.append(f"💡 {feedback.improvement_tips}")
        formatted_output.append(f"⭐ {feedback.overall_rating}")
        
        # 例句
        formatted_output.append("\n💬 例句:")
        for i, example in enumerate(response.conversation_examples, 1):
            formatted_output.append(f"{i}. {example.example} ({example.difficulty})")
        
        # Bot回复
        bot_reply = response.bot_response
        formatted_output.append(f"\n🤖 {bot_reply.reply}")
        
        return "\n".join(formatted_output)
    
    @staticmethod
    def format_html_response(response: AgentResponse) -> str:
        """
        格式化代理响应为HTML格式（用于Web界面）
        
        Args:
            response: 代理响应对象
            
        Returns:
            HTML格式的字符串
        """
        html_parts = []
        
        # 教学点评部分
        feedback = response.teaching_feedback
        html_parts.append("""
        <div style="background-color: #f8f9fa; padding: 15px; border-radius: 8px; margin: 10px 0;">
            <h3 style="color: #007bff; margin-top: 0;">🎓 教学点评</h3>
            <p><strong>📝 语法分析:</strong> {}</p>
            <p><strong>📚 词汇建议:</strong> {}</p>
            <p><strong>💡 改进建议:</strong> {}</p>
            <p><strong>⭐ 整体评价:</strong> {}</p>
        </div>
        """.format(feedback.grammar_analysis, feedback.vocabulary_suggestions, 
                  feedback.improvement_tips, feedback.overall_rating))
        
        # 例句部分
        html_parts.append("""
        <div style="background-color: #e8f5e8; padding: 15px; border-radius: 8px; margin: 10px 0;">
            <h3 style="color: #28a745; margin-top: 0;">💬 对话例句</h3>
        """)
        
        for i, example in enumerate(response.conversation_examples, 1):
            html_parts.append("""
            <div style="margin: 10px 0; padding: 10px; background-color: white; border-radius: 5px;">
                <p><strong>{}. {}</strong></p>
                <p style="color: #666; font-size: 0.9em;">场景: {}</p>
                <p style="color: #666; font-size: 0.9em;">难度: {}</p>
            </div>
            """.format(i, example.example, example.context, example.difficulty))
        
        html_parts.append("</div>")
        
        # Bot回复部分
        bot_reply = response.bot_response
        html_parts.append("""
        <div style="background-color: #fff3cd; padding: 15px; border-radius: 8px; margin: 10px 0;">
            <h3 style="color: #856404; margin-top: 0;">🤖 Bot回复</h3>
            <p><strong>💭 回复:</strong> {}</p>
            <p><strong>🎭 语气:</strong> {}</p>
        """.format(bot_reply.reply, bot_reply.tone))
        
        if bot_reply.follow_up_question:
            html_parts.append('<p><strong>❓ 后续问题:</strong> {}</p>'.format(bot_reply.follow_up_question))
        
        html_parts.append("</div>")
        
        return "".join(html_parts)
    
    @staticmethod
    def parse_json_response(json_str: str) -> Optional[AgentResponse]:
        """
        解析JSON响应字符串为AgentResponse对象
        
        Args:
            json_str: JSON字符串
            
        Returns:
            AgentResponse对象或None
        """
        try:
            data = json.loads(json_str)
            return AgentResponse(**data)
        except (json.JSONDecodeError, ValueError) as e:
            print(f"解析JSON响应失败: {e}")
            return None
