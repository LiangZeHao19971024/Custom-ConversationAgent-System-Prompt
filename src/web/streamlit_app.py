"""
Streamlit Web界面
提供用户友好的交互体验
"""

import streamlit as st
import os
from typing import Optional

from src.agent.conversation_agent import ConversationAgent
from src.models.response_models import AgentResponse
from src.utils.formatter import ResponseFormatter

# 页面配置
st.set_page_config(
    page_title="ConversationAgent 英语教学助手",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feedback-box {
        background-color: #f0f8ff;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .example-box {
        background-color: #f0fff0;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .bot-box {
        background-color: #fff8dc;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """初始化会话状态"""
    if 'agent' not in st.session_state:
        try:
            st.session_state.agent = ConversationAgent()
            st.session_state.conversation_started = False
            st.session_state.current_topic = "general"
        except ValueError as e:
            st.error(f"初始化失败: {e}")
            st.info("请在项目根目录创建.env文件并设置OPENAI_API_KEY")
            st.stop()

def display_header():
    """显示页面头部"""
    st.markdown('<h1 class="main-header">🎓 ConversationAgent 英语教学助手</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">智能英语对话练习，提供个性化教学指导</p>', unsafe_allow_html=True)

def display_sidebar():
    """显示侧边栏"""
    with st.sidebar:
        st.header("⚙️ 设置")
        
        # 主题选择
        st.subheader("📝 选择对话主题")
        topics = {
            "日常生活": "daily_life",
            "工作学习": "work_study", 
            "兴趣爱好": "hobbies",
            "社交活动": "social_activities",
            "科技话题": "technology",
            "健康生活": "health_lifestyle",
            "自定义": "custom"
        }
        
        selected_topic = st.selectbox("选择主题:", list(topics.keys()))
        
        if selected_topic == "自定义":
            custom_topic = st.text_input("请输入自定义主题:")
            if custom_topic:
                st.session_state.current_topic = custom_topic
        else:
            st.session_state.current_topic = topics[selected_topic]
        
        # 格式化选项
        st.subheader("🎨 显示格式")
        format_type = st.selectbox(
            "选择显示格式:",
            ["详细格式", "紧凑格式", "JSON格式", "HTML格式"],
            index=0
        )
        
        format_map = {
            "详细格式": "detailed",
            "紧凑格式": "compact", 
            "JSON格式": "json",
            "HTML格式": "html"
        }
        
        st.session_state.format_type = format_map[format_type]
        
        # 操作按钮
        st.subheader("🛠️ 操作")
        if st.button("🔄 清空对话历史"):
            st.session_state.agent.clear_history()
            st.session_state.conversation_started = False
            st.success("对话历史已清空")
        
        if st.button("📋 显示主题建议"):
            st.info(st.session_state.agent.get_topic_suggestions())

def display_conversation_area():
    """显示对话区域"""
    st.header("💬 开始对话")
    
    # 显示当前主题
    st.info(f"当前主题: {st.session_state.current_topic}")
    
    # 用户输入
    user_input = st.text_area(
        "请输入你的英语表达或问题:",
        height=100,
        placeholder="例如: Hello, how are you today?"
    )
    
    # 发送按钮
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        send_button = st.button("🚀 发送", use_container_width=True)
    
    # 处理用户输入
    if send_button and user_input.strip():
        with st.spinner("AI正在分析你的表达..."):
            try:
                response = st.session_state.agent.get_response(
                    user_input, 
                    st.session_state.current_topic
                )
                
                if response:
                    st.session_state.conversation_started = True
                    display_response(response)
                else:
                    st.error("获取响应失败，请重试")
                    
            except Exception as e:
                st.error(f"发生错误: {e}")
                st.info("请检查网络连接和API配置")

def display_response(response: AgentResponse):
    """显示AI响应"""
    st.header("🤖 AI教学指导")
    
    # 根据格式类型显示
    if st.session_state.format_type == "html":
        st.markdown(ResponseFormatter.format_html_response(response), unsafe_allow_html=True)
    else:
        formatted_response = st.session_state.agent.format_response(
            response, 
            st.session_state.format_type
        )
        
        if st.session_state.format_type == "json":
            st.json(response.dict())
        else:
            st.text_area("AI响应:", formatted_response, height=400, disabled=True)
    
    # 添加下载按钮
    if st.button("📥 下载响应"):
        download_response(response)

def download_response(response: AgentResponse):
    """下载响应内容"""
    import json
    from datetime import datetime
    
    # 创建下载内容
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"conversation_response_{timestamp}.json"
    
    # 转换为JSON
    response_data = response.dict()
    response_data['timestamp'] = timestamp
    response_data['topic'] = st.session_state.current_topic
    
    # 提供下载
    st.download_button(
        label="💾 下载JSON文件",
        data=json.dumps(response_data, ensure_ascii=False, indent=2),
        file_name=filename,
        mime="application/json"
    )

def display_features():
    """显示功能特性"""
    st.header("✨ 功能特性")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### 🎓 教学点评
        - 语法正确性分析
        - 词汇使用建议
        - 表达自然度评估
        - 个性化改进建议
        """)
    
    with col2:
        st.markdown("""
        ### 💬 对话例句
        - 自动生成3个例句
        - 不同难度级别
        - 场景化使用说明
        - 推进对话发展
        """)
    
    with col3:
        st.markdown("""
        ### 🤖 智能回复
        - 自然对话体验
        - 上下文理解
        - 友好互动风格
        - 后续问题引导
        """)

def main():
    """主函数"""
    # 初始化
    initialize_session_state()
    
    # 显示页面头部
    display_header()
    
    # 显示侧边栏
    display_sidebar()
    
    # 显示功能特性
    with st.expander("📖 功能特性", expanded=False):
        display_features()
    
    # 显示对话区域
    display_conversation_area()
    
    # 显示使用说明
    with st.expander("📚 使用说明", expanded=False):
        st.markdown("""
        ### 如何使用：
        1. **选择主题**: 在侧边栏选择你感兴趣的对话主题
        2. **输入表达**: 在文本框中输入你的英语表达或问题
        3. **获取指导**: 点击发送按钮，AI会提供详细的教学指导
        4. **查看反馈**: 系统会显示语法分析、词汇建议和改进建议
        5. **学习例句**: 查看3个用于推进对话的英语例句
        6. **继续对话**: 根据Bot的回复继续练习
        
        ### 提示：
        - 尽量使用完整的英语句子
        - 可以询问语法、词汇或表达方式
        - 系统会记住对话历史，提供连贯的学习体验
        - 支持多种显示格式，满足不同需求
        """)

if __name__ == "__main__":
    main()
