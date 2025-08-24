"""
ConversationAgent 使用示例
展示如何使用对话代理进行英语教学指导
"""

import os
from src.agent.conversation_agent import ConversationAgent
from src.models.response_models import AgentResponse


def example_basic_usage():
    """基本使用示例"""
    print("=" * 60)
    print("🎓 ConversationAgent 基本使用示例")
    print("=" * 60)
    
    try:
        # 初始化对话代理
        agent = ConversationAgent()
        
        # 示例用户输入
        user_inputs = [
            "Hello, how are you today?",
            "I want to improve my English speaking skills.",
            "What's the weather like in your city?"
        ]
        
        for i, user_input in enumerate(user_inputs, 1):
            print(f"\n📝 示例 {i}: {user_input}")
            print("-" * 40)
            
            # 获取AI响应
            response = agent.get_response(user_input, "daily_life")
            
            if response:
                # 显示详细格式的响应
                formatted_response = agent.format_response(response, "detailed")
                print(formatted_response)
            else:
                print("❌ 获取响应失败")
            
            print("\n" + "=" * 60)
    
    except Exception as e:
        print(f"❌ 示例运行失败: {e}")


def example_different_formats():
    """不同格式显示示例"""
    print("\n" + "=" * 60)
    print("🎨 不同格式显示示例")
    print("=" * 60)
    
    try:
        agent = ConversationAgent()
        user_input = "I'm learning English and need some help with grammar."
        
        print(f"📝 用户输入: {user_input}")
        print("-" * 40)
        
        response = agent.get_response(user_input, "work_study")
        
        if response:
            # 显示不同格式
            formats = ["detailed", "compact", "json"]
            
            for format_type in formats:
                print(f"\n📋 {format_type.upper()} 格式:")
                print("-" * 20)
                formatted_response = agent.format_response(response, format_type)
                print(formatted_response)
                print("\n" + "-" * 40)
    
    except Exception as e:
        print(f"❌ 格式示例运行失败: {e}")


def example_topic_variations():
    """不同主题示例"""
    print("\n" + "=" * 60)
    print("🌍 不同主题示例")
    print("=" * 60)
    
    try:
        agent = ConversationAgent()
        
        topics_and_inputs = [
            ("daily_life", "What do you usually do on weekends?"),
            ("work_study", "I have a job interview tomorrow. Any advice?"),
            ("hobbies", "I love playing guitar and reading books."),
            ("technology", "What do you think about artificial intelligence?"),
            ("health_lifestyle", "How can I maintain a healthy lifestyle?")
        ]
        
        for topic, user_input in topics_and_inputs:
            print(f"\n🎯 主题: {topic}")
            print(f"📝 输入: {user_input}")
            print("-" * 40)
            
            response = agent.get_response(user_input, topic)
            
            if response:
                # 显示紧凑格式
                formatted_response = agent.format_response(response, "compact")
                print(formatted_response)
            else:
                print("❌ 获取响应失败")
            
            print("\n" + "-" * 40)
    
    except Exception as e:
        print(f"❌ 主题示例运行失败: {e}")


def example_error_handling():
    """错误处理示例"""
    print("\n" + "=" * 60)
    print("⚠️ 错误处理示例")
    print("=" * 60)
    
    try:
        # 测试无效输入
        agent = ConversationAgent()
        
        # 空输入
        print("📝 测试空输入:")
        response = agent.get_response("", "general")
        if response is None:
            print("✅ 正确处理空输入")
        
        # 特殊字符输入
        print("\n📝 测试特殊字符:")
        response = agent.get_response("!@#$%^&*()", "general")
        if response:
            print("✅ 正确处理特殊字符")
        
        # 超长输入
        print("\n📝 测试超长输入:")
        long_input = "This is a very long input " * 50
        response = agent.get_response(long_input, "general")
        if response:
            print("✅ 正确处理超长输入")
    
    except Exception as e:
        print(f"❌ 错误处理示例运行失败: {e}")


def main():
    """主函数"""
    print("🚀 ConversationAgent 使用示例")
    print("请确保已设置 OPENAI_API_KEY 环境变量")
    print("=" * 60)
    
    # 检查API密钥
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ 未设置 OPENAI_API_KEY 环境变量")
        print("💡 请在 .env 文件中设置你的 OpenAI API 密钥")
        return
    
    # 运行示例
    example_basic_usage()
    example_different_formats()
    example_topic_variations()
    example_error_handling()
    
    print("\n✅ 所有示例运行完成！")


if __name__ == "__main__":
    main()
