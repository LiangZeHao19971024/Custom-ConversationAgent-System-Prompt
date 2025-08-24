"""
ConversationAgent 主程序入口
提供命令行版本的交互界面
"""

import os
import sys
from typing import Optional

from src.agent.conversation_agent import ConversationAgent
from src.models.response_models import AgentResponse


def print_banner():
    """打印程序横幅"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🎓 ConversationAgent                      ║
    ║                    英语教学助手 v1.0                          ║
    ║                                                              ║
    ║  功能特性:                                                    ║
    ║  • 智能教学点评 (语法、词汇、表达)                            ║
    ║  • 生成3个推进对话的英语例句                                  ║
    ║  • 格式化Bot回复内容                                          ║
    ║  • 支持多种对话主题                                           ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_help():
    """打印帮助信息"""
    help_text = """
    📖 使用说明:
    
    1. 输入你的英语表达或问题
    2. 系统会提供详细的教学指导
    3. 包含语法分析、词汇建议和改进建议
    4. 生成3个用于推进对话的英语例句
    5. 提供Bot的友好回复
    
    🎯 命令:
    - help: 显示帮助信息
    - topics: 显示主题建议
    - clear: 清空对话历史
    - format: 切换显示格式 (detailed/compact/json)
    - quit/exit: 退出程序
    
    💡 提示:
    - 尽量使用完整的英语句子
    - 可以询问语法、词汇或表达方式
    - 系统会记住对话历史，提供连贯的学习体验
    """
    print(help_text)


def get_user_input(prompt: str = "请输入你的英语表达或问题: ") -> str:
    """获取用户输入"""
    try:
        return input(prompt).strip()
    except KeyboardInterrupt:
        print("\n\n👋 再见！")
        sys.exit(0)


def display_response(response: AgentResponse, format_type: str = "detailed"):
    """显示响应内容"""
    print("\n" + "="*60)
    print("🤖 AI教学指导")
    print("="*60)
    
    if format_type == "json":
        import json
        print(json.dumps(response.dict(), ensure_ascii=False, indent=2))
    else:
        # 使用详细格式显示
        feedback = response.teaching_feedback
        print(f"\n🎓 教学点评:")
        print(f"📝 语法分析: {feedback.grammar_analysis}")
        print(f"📚 词汇建议: {feedback.vocabulary_suggestions}")
        print(f"💡 改进建议: {feedback.improvement_tips}")
        print(f"⭐ 整体评价: {feedback.overall_rating}")
        
        print(f"\n💬 对话例句 (3个):")
        for i, example in enumerate(response.conversation_examples, 1):
            print(f"\n{i}. {example.example}")
            print(f"   场景: {example.context}")
            print(f"   难度: {example.difficulty}")
        
        bot_reply = response.bot_response
        print(f"\n🤖 Bot回复:")
        print(f"💭 回复: {bot_reply.reply}")
        print(f"🎭 语气: {bot_reply.tone}")
        if bot_reply.follow_up_question:
            print(f"❓ 后续问题: {bot_reply.follow_up_question}")
    
    print("="*60)


def main():
    """主函数"""
    print_banner()
    
    try:
        # 初始化对话代理
        agent = ConversationAgent()
        print("✅ 系统初始化成功！")
        
    except ValueError as e:
        print(f"❌ 初始化失败: {e}")
        print("💡 请在项目根目录创建.env文件并设置OPENAI_API_KEY")
        print("📝 示例: OPENAI_API_KEY=your_api_key_here")
        return
    
    # 初始化变量
    current_topic = "general"
    format_type = "detailed"
    
    print_help()
    print("\n🚀 开始你的英语学习之旅吧！")
    
    while True:
        try:
            # 获取用户输入
            user_input = get_user_input(f"\n[{current_topic}] > ")
            
            # 处理特殊命令
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 再见！")
                break
            elif user_input.lower() == 'help':
                print_help()
                continue
            elif user_input.lower() == 'topics':
                print("\n📋 主题建议:")
                print(agent.get_topic_suggestions())
                continue
            elif user_input.lower() == 'clear':
                agent.clear_history()
                print("✅ 对话历史已清空")
                continue
            elif user_input.lower() == 'format':
                formats = ['detailed', 'compact', 'json']
                current_index = formats.index(format_type)
                format_type = formats[(current_index + 1) % len(formats)]
                print(f"✅ 显示格式已切换为: {format_type}")
                continue
            elif user_input.lower().startswith('topic:'):
                current_topic = user_input[6:].strip()
                print(f"✅ 主题已切换为: {current_topic}")
                continue
            elif not user_input:
                continue
            
            # 获取AI响应
            print("🤔 AI正在分析你的表达...")
            response = agent.get_response(user_input, current_topic)
            
            if response:
                display_response(response, format_type)
            else:
                print("❌ 获取响应失败，请重试")
                
        except KeyboardInterrupt:
            print("\n\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")
            print("💡 请检查网络连接和API配置")


if __name__ == "__main__":
    main()
