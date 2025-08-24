"""
ConversationAgent 快速启动脚本
提供多种运行选项
"""

import os
import sys
import subprocess
from pathlib import Path


def check_dependencies():
    """检查依赖是否安装"""
    try:
        import openai
        import streamlit
        import pydantic
        import dotenv
        print("✅ 所有依赖已安装")
        return True
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")
        print("💡 请运行: pip install -r requirements.txt")
        return False


def check_env_file():
    """检查环境变量文件"""
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️ 未找到 .env 文件")
        print("💡 请创建 .env 文件并设置 OPENAI_API_KEY")
        print("📝 示例内容:")
        print("OPENAI_API_KEY=your_openai_api_key_here")
        print("OPENAI_MODEL=gpt-3.5-turbo")
        return False
    
    # 检查API密钥是否设置
    from dotenv import load_dotenv
    load_dotenv()
    
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ 未在 .env 文件中设置 OPENAI_API_KEY")
        return False
    
    print("✅ 环境变量配置正确")
    return True


def run_cli():
    """运行命令行版本"""
    print("🚀 启动命令行版本...")
    subprocess.run([sys.executable, "main.py"])


def run_web():
    """运行Web版本"""
    print("🌐 启动Web版本...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "src/web/streamlit_app.py"])


def run_example():
    """运行示例"""
    print("📚 运行使用示例...")
    subprocess.run([sys.executable, "example_usage.py"])


def show_menu():
    """显示菜单"""
    print("\n" + "=" * 50)
    print("🎓 ConversationAgent 启动菜单")
    print("=" * 50)
    print("1. 🖥️  命令行版本 (CLI)")
    print("2. 🌐  Web界面版本 (Streamlit)")
    print("3. 📚 运行使用示例")
    print("4. ⚙️  检查系统配置")
    print("5. ❓ 显示帮助信息")
    print("0. 🚪 退出")
    print("=" * 50)


def show_help():
    """显示帮助信息"""
    help_text = """
    📖 ConversationAgent 帮助信息
    
    🎯 功能特性:
    • 智能英语教学点评 (语法、词汇、表达)
    • 生成3个推进对话的英语例句
    • 格式化Bot回复内容
    • 支持多种对话主题和显示格式
    
    🚀 运行方式:
    1. 命令行版本: 适合快速测试和脚本集成
    2. Web界面版本: 提供友好的图形界面
    3. 使用示例: 展示各种功能的使用方法
    
    ⚙️ 配置要求:
    • Python 3.8+
    • OpenAI API密钥
    • 网络连接
    
    📝 使用步骤:
    1. 安装依赖: pip install -r requirements.txt
    2. 配置环境: 创建 .env 文件并设置 API 密钥
    3. 选择运行方式: 命令行或Web界面
    4. 开始对话: 输入英语表达获取教学指导
    
    💡 提示:
    • 首次使用建议先运行"检查系统配置"
    • Web版本提供更丰富的交互体验
    • 可以随时切换主题和显示格式
    """
    print(help_text)


def main():
    """主函数"""
    print("🎓 ConversationAgent 英语教学助手")
    print("版本: 1.0.0")
    
    while True:
        show_menu()
        
        try:
            choice = input("\n请选择运行方式 (0-5): ").strip()
            
            if choice == "0":
                print("👋 再见！")
                break
            elif choice == "1":
                if check_dependencies() and check_env_file():
                    run_cli()
                else:
                    print("❌ 系统配置检查失败，请先解决配置问题")
            elif choice == "2":
                if check_dependencies() and check_env_file():
                    run_web()
                else:
                    print("❌ 系统配置检查失败，请先解决配置问题")
            elif choice == "3":
                if check_dependencies() and check_env_file():
                    run_example()
                else:
                    print("❌ 系统配置检查失败，请先解决配置问题")
            elif choice == "4":
                print("\n🔍 检查系统配置...")
                deps_ok = check_dependencies()
                env_ok = check_env_file()
                
                if deps_ok and env_ok:
                    print("✅ 系统配置正常，可以开始使用！")
                else:
                    print("❌ 系统配置有问题，请根据提示进行修复")
            elif choice == "5":
                show_help()
            else:
                print("❌ 无效选择，请输入 0-5 之间的数字")
                
        except KeyboardInterrupt:
            print("\n\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")


if __name__ == "__main__":
    main()
