"""
控制SmartEssayMate的工作流程
仿照狼人杀的回合制流程
"""

from typing import List, Dict, Any
from agents import *
from essay_state import EssayState

class EssayWorkflow:
    """论文写作工作流程控制器"""
    
    def __init__(self, topic: str, essay_type: str = "argumentative"):
        self.state = EssayState(topic=topic, essay_type=essay_type)
        
        # 初始化所有智能体
        self.agents = {
            "topic_explorer": TopicExplorer(),
            "blueprint_designer": BlueprintDesigner(),
            "content_weaver": ContentWeaver(),
            "devils_advocate": DevilsAdvocate(),
            "academic_language_coach": AcademicLanguageCoach(),
            "format_butler": FormatButler(),
            "citation_assistant": CitationAssistant(),
            "plagiarism_sentinel": PlagiarismSentinel(),
            "time_manager": TimeManager()
        }
        
        # 定义工作流程阶段
        self.workflow_stages = [
            "topic_exploration",
            "outline_design", 
            "drafting",
            "critical_review",
            "language_polishing",
            "citation_management",
            "formatting",
            "plagiarism_check",
            "time_planning"
        ]
    
    def _display_angles(self, result: Dict):
        """显示探索的角度"""
        if "angles_discovered" not in result:
            print("未生成有效的研究角度")
            return
            
        print("\n🔍 探索到的论文角度:")
        for i, angle in enumerate(result["angles_discovered"], 1):
            print(f"\n{i}. {angle['title']}")
            print(f"   描述: {angle['description']}")
            print(f"   视角: {angle['disciplinary_lens']}")
            print(f"   方法: {angle['creative_technique']}")
            print(f"   优势: {', '.join(angle['strengths'][:2])}")
            print(f"   挑战: {', '.join(angle['challenges'][:2])}")
            print(f"   难度: {angle['difficulty_level']}")
    
    def _display_outline(self, result: Dict):
        """显示论文大纲"""
        print("\n📝 论文大纲设计:")
        
        if "outline" not in result:
            print("未生成有效的大纲")
            return
            
        outline = result["outline"]
        
        if "sections" in outline:
            print(f"\n标题: {outline.get('title', '未命名')}")
            print("-" * 40)
            
            for section in outline["sections"]:
                indent = "  " * section.get("level", 0)
                print(f"\n{indent}📄 {section['name']} ({section.get('estimated_words', 0)}字)")
                print(f"{indent}   目的: {section.get('purpose', '未指定')}")
                
                if "key_points" in section:
                    print(f"{indent}   要点:")
                    for point in section["key_points"][:3]:  # 只显示前3个
                        print(f"{indent}   • {point}")
                
                if "subsections" in section:
                    print(f"{indent}   子章节:")
                    for sub in section["subsections"][:2]:  # 只显示前2个子章节
                        print(f"{indent}     └─ {sub.get('name', '未命名')}")
    
    def _display_critiques(self, result: Dict):
        """显示批评意见"""
        print("\n⚠️  批判性审阅意见:")
        
        if "overall_assessment" in result:
            assessment = result["overall_assessment"]
            print(f"\n📊 总体评估:")
            print(f"   分数: {assessment.get('score', 0)}/100")
            print(f"   等级: {assessment.get('grade', '未评估')}")
            
            if "strengths" in assessment:
                print(f"   优点: {', '.join(assessment['strengths'][:2])}")
            
            if "weaknesses" in assessment:
                print(f"   不足: {', '.join(assessment['weaknesses'][:2])}")
        
        if "chapter_critiques" in result:
            print(f"\n📄 分章节反馈:")
            for critique in result["chapter_critiques"][:3]:  # 只显示前3章
                print(f"\n  {critique.get('chapter', '未知章节')}:")
                print(f"    严重性: {critique.get('severity', '未知')}")
                print(f"    问题: {', '.join(critique.get('issues', [])[:2])}") 
    """论文写作工作流程控制器"""
    
    def __init__(self, topic: str, essay_type: str = "argumentative"):
        self.state = EssayState(topic=topic, essay_type=essay_type)
        
        # 初始化所有智能体
        self.agents = {
            "topic_explorer": TopicExplorer(),
            "blueprint_designer": BlueprintDesigner(),
            "content_weaver": ContentWeaver(),
            "devils_advocate": DevilsAdvocate(),
            # 可以添加更多
        }
        
        # 定义工作流程阶段
        self.workflow_stages = [
            "topic_exploration",
            "outline_design", 
            "drafting",
            "critical_review",
            "language_polishing",
            "formatting"
        ]
    
    def run_full_workflow(self) -> Dict[str, Any]:
        """运行完整工作流程"""
        print("=" * 60)
        print("SmartEssayMate 智能论文协作系统")
        print("=" * 60)
        
        results = {}
        
        for stage in self.workflow_stages:
            print(f"\n▶️  进入阶段: {stage}")
            self.state.current_stage = stage
            
            result = self._execute_stage(stage)
            results[stage] = result
            
            # 更新状态
            if stage == "topic_exploration":
                # 假设用户选择了第一个角度
                if "angles" in result:
                    self.state.selected_angle = result["angles"][0]
            elif stage == "outline_design":
                self.state.outline = result.get("outline", {})
            elif stage == "drafting":
                self.state.draft = result.get("content", {})
            
            self.state.update_stage(stage)
            
            # 显示进度
            self._display_progress()
            
            # 用户确认继续（模拟）
            if stage != self.workflow_stages[-1]:
                continue_input = input("\n按Enter继续下一阶段，或输入'q'退出: ")
                if continue_input.lower() == 'q':
                    break
        
        print("\n✅ 论文写作流程完成!")
        return results
    
    def _execute_stage(self, stage: str) -> Dict[str, Any]:
        """执行特定阶段"""
        stage_agents = {
            "topic_exploration": "topic_explorer",
            "outline_design": "blueprint_designer", 
            "drafting": "content_weaver",
            "critical_review": "devils_advocate"
        }
        
        agent_name = stage_agents.get(stage)
        if agent_name and agent_name in self.agents:
            agent = self.agents[agent_name]
            return agent.perform_task(self.state)
        else:
            return {"error": f"未找到处理阶段 {stage} 的智能体"}
    
    def _display_progress(self):
        """显示当前进度"""
        state_dict = self.state.to_dict()
        print(f"\n📊 当前进度:")
        print(f"  主题: {state_dict['topic']}")
        print(f"  阶段: {state_dict['current_stage']}")
        print(f"  进度: {state_dict['progress']}")
        print(f"  字数: {state_dict['word_count']}")
        
        if self.state.selected_angle:
            print(f"  选定角度: {self.state.selected_angle['title']}")
    
    def interactive_mode(self):
        """交互模式：用户可以选择和控制"""
        print("进入交互模式...")
        
        while True:
            print("\n选择操作:")
            print("1. 探索论文角度")
            print("2. 设计论文大纲")
            print("3. 撰写内容")
            print("4. 批判性审阅")
            print("5. 查看当前状态")
            print("6. 退出")
            
            choice = input("请输入选项 (1-6): ")
            
            if choice == "1":
                result = self.agents["topic_explorer"].perform_task(self.state)
                self._display_angles(result)
                
                # 让用户选择角度
                if "angles" in result:
                    angle_choice = input("请选择角度 (1-3) 或按Enter使用推荐: ")
                    if angle_choice in ["1", "2", "3"]:
                        self.state.selected_angle = result["angles"][int(angle_choice)-1]
                    else:
                        self.state.selected_angle = result["recommendation"]
                    print(f"✅ 已选择: {self.state.selected_angle['title']}")
            
            elif choice == "2":
                if not self.state.selected_angle:
                    print("请先选择论文角度")
                    continue
                result = self.agents["blueprint_designer"].perform_task(self.state)
                self.state.outline = result.get("outline", {})
                self._display_outline(result)
            
            elif choice == "3":
                if not self.state.outline:
                    print("请先设计论文大纲")
                    continue
                result = self.agents["content_weaver"].perform_task(self.state)
                self.state.draft = result.get("content", {})
                print(f"✅ 已撰写 {len(self.state.draft)} 个章节")
            
            elif choice == "4":
                if not self.state.draft:
                    print("请先生成论文草稿")
                    continue
                result = self.agents["devils_advocate"].perform_task(self.state)
                self._display_critiques(result)
            
            elif choice == "5":
                self._display_progress()
            
            elif choice == "6":
                print("退出系统")
                break
    
    def _display_angles(self, result: Dict):
        """显示探索的角度"""
        print("\n🔍 探索到的论文角度:")
        for i, angle in enumerate(result.get("angles", []), 1):
            print(f"\n{i}. {angle['title']}")
            print(f"   描述: {angle['description']}")
            print(f"   优势: {', '.join(angle['strengths'])}")
            print(f"   挑战: {', '.join(angle['challenges'])}")
            print(f"   适合: {angle['recommended_for']}")
    
    def _display_outline(self, result: Dict):
        """显示论文大纲"""
        print("\n📝 论文大纲设计:")
        outline = result.get("outline", {})
        if "sections" in outline:
            for section in outline["sections"]:
                print(f"\n{section['name']} ({section['estimated_words']}字)")
                print(f"  目的: {section['purpose']}")
                if "key_points" in section:
                    for point in section["key_points"]:
                        print(f"  • {point}")
    
    def _display_critiques(self, result: Dict):
        """显示批评意见"""
        print("\n⚠️  批判性审阅意见:")
        for critique in result.get("critiques", []):
            print(f"\n📄 {critique['chapter']} (严重性: {critique['severity']})")
            for issue in critique["issues"]:
                print(f"  • {issue}")
            if "specific_example" in critique:
                print(f"  例子: {critique['specific_example']}")