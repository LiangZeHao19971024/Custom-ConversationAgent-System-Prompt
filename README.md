# ConversationAgent 教学指导系统

这是一个基于AI的英语对话教学指导系统，能够提供个性化的英语学习体验。

## 功能特性

- 🤖 智能对话代理，模拟真实英语对话场景
- 📚 自动生成3个推进对话的英语例句
- 💡 提供详细的教学点评和学习建议
- 🎯 格式化输出，包含教学点评、例句和Bot角色回复
- 🌐 支持多种对话主题和难度级别

## 项目结构

```
12/
├── requirements.txt          # 项目依赖
├── README.md                # 项目说明
├── .env.example             # 环境变量示例
├── src/
│   ├── __init__.py
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── conversation_agent.py    # 对话代理核心逻辑
│   │   └── system_prompts.py        # 系统提示词
│   ├── models/
│   │   ├── __init__.py
│   │   └── response_models.py       # 响应数据模型
│   ├── utils/
│   │   ├── __init__.py
│   │   └── formatter.py             # 格式化工具
│   └── web/
│       ├── __init__.py
│       └── streamlit_app.py         # Web界面
└── main.py                  # 主程序入口
```

## 安装和运行

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 配置环境变量：
```bash
cp .env.example .env
# 编辑 .env 文件，添加你的 OpenAI API Key
```

3. 运行程序：
```bash
# 命令行版本
python main.py

# Web界面版本
streamlit run src/web/streamlit_app.py
```

## 使用说明

1. 启动程序后，系统会提示你选择对话主题
2. 输入你的英语表达或问题
3. 系统会返回：
   - 教学点评：针对你的表达进行点评
   - 3个例句：用于推进对话的英语例句
   - Bot回复：模拟对话伙伴的回复

## 技术栈

- Python 3.8+
- OpenAI GPT API
- Streamlit (Web界面)
- Pydantic (数据验证)
- Python-dotenv (环境变量管理)
