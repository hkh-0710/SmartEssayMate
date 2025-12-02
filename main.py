"""
主程序入口
仿照狼人杀的main.py结构
"""

import sys
from workflow import EssayWorkflow

def main():
    """主函数"""
    print("欢迎使用 SmartEssayMate 智能论文协作系统!")
    print("版本: 1.0")
    print("-" * 50)
    
    # 获取论文主题
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("请输入你的论文主题: ")
    
    if not topic:
        topic = "社交媒体对青少年心理健康的影响"
        print(f"使用示例主题: {topic}")
    
    # 选择模式
    print("\n请选择运行模式:")
    print("1. 完整自动流程 (演示用)")
    print("2. 交互式流程 (用户控制)")
    
    mode_choice = input("请输入选项 (1或2): ")
    
    # 创建工作流
    workflow = EssayWorkflow(topic=topic)
    
    if mode_choice == "1":
        # 自动运行完整流程
        results = workflow.run_full_workflow()
        
        # 保存结果
        with open("essay_result.txt", "w", encoding="utf-8") as f:
            f.write(f"论文主题: {topic}\n")
            f.write("=" * 50 + "\n")
            for stage, result in results.items():
                f.write(f"\n阶段: {stage}\n")
                if "content" in result:
                    for chapter, content in result["content"].items():
                        f.write(f"\n{chapter}:\n{content}\n")
        
        print(f"\n结果已保存到 essay_result.txt")
        
    elif mode_choice == "2":
        # 交互模式
        workflow.interactive_mode()
    
    else:
        print("无效选择，使用交互模式")
        workflow.interactive_mode()

if __name__ == "__main__":
    main()