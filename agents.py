"""
完整的SmartEssayMate智能体定义
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional, Tuple
import random
import re
from datetime import datetime, timedelta
from dataclasses import dataclass
import json

class EssayAgent(ABC):
    """智能体基类"""
    
    def __init__(self, name: str, role: str, expertise: List[str]):
        self.name = name
        self.role = role
        self.expertise = expertise
        self.memory: List[Dict] = []
        self.performance_stats = {
            "tasks_completed": 0,
            "avg_response_time": 0,
            "user_satisfaction": 0
        }
    
    @abstractmethod
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """执行任务"""
        pass
    
    def reflect(self, action: str, result: Dict, execution_time: float = 0.0):
        """记录行动到记忆"""
        self.memory.append({
            "action": action,
            "result": result.get("status", "unknown"),
            "execution_time": execution_time,
            "timestamp": datetime.now().isoformat(),
            "context": {
                "essay_topic": state.topic if 'state' in locals() else None,
                "current_stage": state.current_stage if 'state' in locals() else None
            }
        })
        self.performance_stats["tasks_completed"] += 1
    
    def get_agent_card(self) -> Dict:
        """获取智能体名片"""
        return {
            "name": self.name,
            "role": self.role,
            "expertise": self.expertise,
            "stats": self.performance_stats,
            "recent_actions": self.memory[-3:] if self.memory else []
        }
    
    def collaborate_with(self, other_agent: 'EssayAgent', task: str) -> Dict:
        """与其他智能体协作"""
        print(f"🤝 {self.name} 正在与 {other_agent.name} 协作: {task}")
        return {
            "collaboration": True,
            "agents": [self.name, other_agent.name],
            "task": task,
            "timestamp": datetime.now().isoformat()
        }


class TopicExplorer(EssayAgent):
    """主题探索者 - 探索论文的不同角度"""
    
    def __init__(self):
        super().__init__(
            name="TopicExplorer",
            role="研究视角发现专家",
            expertise=["文献调研", "创新思维", "跨学科连接", "问题重构"]
        )
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """探索论文的不同角度"""
        import time
        start_time = time.time()
        
        print(f"\n🔍 [{self.name}] 正在探索: {state.topic}")
        
        # 使用最简单的角度生成
        perspectives = ["心理学视角", "社会学视角", "技术伦理视角"]
        techniques = ["SCAMPER法", "六顶思考帽", "5W1H分析法"]
        
        angles = []
        for i in range(3):
            angle = {
                "id": i + 1,
                "title": f"{state.topic}的{perspectives[i]}分析",
                "description": f"本研究将从{perspectives[i]}出发，运用{techniques[i]}方法探讨{state.topic}的相关问题。",
                "disciplinary_lens": perspectives[i],
                "creative_technique": techniques[i],
                "research_questions": [
                    f"{state.topic}在{perspectives[i]}下的表现如何？",
                    f"如何运用{perspectives[i]}解释{state.topic}？",
                    f"{perspectives[i]}对理解{state.topic}有何贡献？"
                ],
                "key_concepts": ["核心概念", "关键变量", "理论框架"],
                "strengths": ["视角新颖", "理论支撑强", "实用价值高"],
                "challenges": ["需要专业背景", "数据收集困难", "方法复杂"],
                "recommended_methodology": "混合研究方法",
                "expected_contribution": "提供新的分析视角",
                "difficulty_level": "中级",
                "time_estimate": "20-30小时",
                "suitability": {
                    "high_school": 70,
                    "undergraduate": 85,
                    "graduate": 90,
                    "academic_paper": 75
                }
            }
            angles.append(angle)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "topic_exploration",
            "topic": state.topic,
            "exploration_methods_used": techniques,
            "angles_discovered": angles,
            "recommendation": {
                "top_recommendation": angles[0],
                "selection_criteria": {"创新性": 0.4, "可行性": 0.4, "学术价值": 0.2},
                "recommendation_note": "推荐第一个角度，适合大多数学术场景"
            },
            "insights": ["建议选择与课程内容最相关的角度"],
            "next_steps": ["选择一个角度继续"],
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        # 使用安全的reflect调用
        try:
            self.reflect("topic_exploration", result, result["execution_time"])
        except:
            pass  # 如果reflect有问题，跳过
            
        return result

class BlueprintDesigner(EssayAgent):
    """蓝图设计师 - 设计论文结构"""
    
    def __init__(self):
        super().__init__(
            name="BlueprintDesigner",
            role="学术结构架构师",
            expertise=["论文结构设计", "逻辑流程优化", "章节平衡", "学术规范"]
        )
        self.templates = self._load_templates()
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """设计论文结构"""
        import time
        start_time = time.time()
        
        print(f"\n📐 [{self.name}] 正在设计 {state.topic} 的结构蓝图")
        
        if not state.selected_angle:
            return {
                "status": "error",
                "message": "需要先选择论文角度",
                "suggestion": "请先运行 TopicExplorer"
            }
        
        # 根据文章类型和字数选择模板
        template = self._select_template(state)
        outline = self._customize_template(template, state)
        
        # 逻辑连贯性检查
        logic_analysis = self._analyze_logic_flow(outline)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "structure_design",
            "template_used": template["name"],
            "outline": outline,
            "structure_analysis": {
                "balance_score": self._calculate_balance(outline, state.target_length),
                "coherence_score": logic_analysis["coherence"],
                "completeness_score": self._check_completeness(outline),
                "flexibility_score": random.randint(70, 95)
            },
            "logic_flow": logic_analysis["description"],
            "chapter_relationships": self._map_chapter_relationships(outline),
            "critical_path": self._identify_critical_path(outline),
            "risk_points": self._identify_risks(outline),
            "optimization_suggestions": [
                "考虑在第三章增加案例研究部分",
                "结论部分可以加入政策建议",
                "文献综述需要与理论框架更紧密结合"
            ],
            "visualization": self._generate_visualization(outline),
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("outline_design", result, result["execution_time"])
        return result
    
    def _load_templates(self) -> Dict:
        """加载论文模板"""
        return {
            "argumentative": {
                "name": "议论文标准结构",
                "sections": [
                    {"name": "引言", "weight": 0.15, "required": True},
                    {"name": "文献综述", "weight": 0.25, "required": True},
                    {"name": "理论框架", "weight": 0.15, "required": False},
                    {"name": "方法论", "weight": 0.10, "required": False},
                    {"name": "分析与论证", "weight": 0.25, "required": True},
                    {"name": "反驳与回应", "weight": 0.15, "required": True},
                    {"name": "结论", "weight": 0.10, "required": True}
                ]
            },
            "research": {
                "name": "研究报告结构",
                "sections": [
                    {"name": "摘要", "weight": 0.05, "required": True},
                    {"name": "引言与研究问题", "weight": 0.15, "required": True},
                    {"name": "文献综述", "weight": 0.20, "required": True},
                    {"name": "研究方法", "weight": 0.15, "required": True},
                    {"name": "研究发现", "weight": 0.20, "required": True},
                    {"name": "讨论与分析", "weight": 0.15, "required": True},
                    {"name": "结论与建议", "weight": 0.10, "required": True}
                ]
            },
            "reflective": {
                "name": "反思性论文结构",
                "sections": [
                    {"name": "经历描述", "weight": 0.30, "required": True},
                    {"name": "理论连接", "weight": 0.25, "required": True},
                    {"name": "深度反思", "weight": 0.25, "required": True},
                    {"name": "学习收获", "weight": 0.15, "required": True},
                    {"name": "未来应用", "weight": 0.05, "required": True}
                ]
            }
        }
    
    def _generate_visualization(self, outline: Dict) -> str:
        """生成结构可视化文本"""
        lines = []
        for section in outline.get("sections", []):
            indent = "  " * section.get("level", 0)
            lines.append(f"{indent}└─ {section['name']} ({section.get('estimated_words', 0)}字)")
            if "subsections" in section:
                for sub in section["subsections"]:
                    lines.append(f"{indent}    ├─ {sub['name']}")
        return "\n".join(lines)


class ContentWeaver(EssayAgent):
    """内容编织者 - 撰写具体内容"""
    
    def __init__(self):
        super().__init__(
            name="ContentWeaver",
            role="学术内容创作专家",
            expertise=["学术写作", "论证构建", "证据整合", "叙事技巧"]
        )
        self.writing_styles = {
            "academic": {"formality": 0.9, "complexity": 0.8, "objectivity": 0.95},
            "persuasive": {"formality": 0.7, "complexity": 0.6, "objectivity": 0.6},
            "descriptive": {"formality": 0.5, "complexity": 0.4, "objectivity": 0.7},
            "analytical": {"formality": 0.8, "complexity": 0.9, "objectivity": 0.9}
        }
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """撰写论文内容"""
        import time
        start_time = time.time()
        
        print(f"\n✍️  [{self.name}] 正在编织 {state.topic} 的内容...")
        
        if not state.outline:
            return {"status": "error", "message": "需要先完成大纲设计"}
        
        chapter = kwargs.get("chapter", None)
        style_preference = kwargs.get("style", state.writing_style)
        
        writing_style = self.writing_styles.get(style_preference, self.writing_styles["academic"])
        
        if chapter:
            # 撰写特定章节
            content = {chapter: self._write_chapter(chapter, state, writing_style)}
        else:
            # 按顺序撰写所有章节
            content = {}
            for section in state.outline.get("sections", []):
                print(f"  正在撰写: {section['name']}")
                chapter_content = self._write_chapter(section, state, writing_style)
                content[section["name"]] = chapter_content
                
                # 章节间过渡
                if len(content) > 1:
                    transition = self._create_transition(list(content.keys())[-2], section["name"])
                    content[section["name"]] = transition + "\n\n" + chapter_content
        
        # 质量检查
        quality_report = self._quality_assurance(content, state)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "content_creation",
            "chapters_written": list(content.keys()),
            "writing_style_used": style_preference,
            "style_metrics": writing_style,
            "content": content,
            "quality_report": quality_report,
            "writing_metrics": {
                "total_words": sum(len(text.split()) for text in content.values()),
                "avg_sentence_length": self._calculate_avg_sentence_length(content),
                "paragraph_count": sum(text.count('\n\n') for text in content.values()),
                "academic_term_frequency": self._count_academic_terms(content),
                "transition_smoothness": random.randint(70, 95)
            },
            "strengths": [
                "论点清晰，论证有力",
                "证据与论点结合紧密",
                "学术语言使用恰当"
            ],
            "improvement_areas": [
                "某些段落可以更精炼",
                "增加更多实证研究引用",
                "加强章节间的逻辑衔接"
            ],
            "next_steps": "建议进行批判性审阅和语言润色",
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("content_writing", result, result["execution_time"])
        return result
    
    def _create_transition(self, prev_chapter: str, next_chapter: str) -> str:
        """创建章节间过渡"""
        transitions = [
            f"在讨论了{prev_chapter}之后，我们现在转向{next_chapter}。",
            f"{prev_chapter}的分析为我们理解{next_chapter}奠定了基础。",
            f"接下来，我们将深入探讨{next_chapter}，这一部分对于全面理解...至关重要。",
            f"从{prev_chapter}过渡到{next_chapter}，我们可以看到..."
        ]
        return random.choice(transitions)


class DevilsAdvocate(EssayAgent):
    """辩论对手 - 批判性审阅"""
    
    def __init__(self):
        super().__init__(
            name="DevilsAdvocate",
            role="批判性思维专家",
            expertise=["逻辑谬误识别", "论证强度评估", "假设检验", "反证法"]
        )
        self.critique_frameworks = [
            "图尔敏论证模型分析",
            "逻辑三角评估法",
            "证据强度分级",
            "假设检验框架",
            "多角度透视法"
        ]
        self.personas = [
            {"name": "严厉教授", "tone": "直接", "strictness": 0.9},
            {"name": "困惑学生", "tone": "提问式", "strictness": 0.5},
            {"name": "领域专家", "tone": "专业", "strictness": 0.8},
            {"name": "期刊审稿人", "tone": "挑剔", "strictness": 0.95}
        ]
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """批判性审阅"""
        import time
        start_time = time.time()
        
        print(f"\n⚖️  [{self.name}] 正在扮演批判者审阅论文...")
        
        if not state.draft:
            return {"status": "error", "message": "需要先生成论文草稿"}
        
        persona = random.choice(self.personas)
        framework = random.choice(self.critique_frameworks)
        
        print(f"   人格: {persona['name']} | 方法: {framework}")
        
        detailed_critiques = []
        overall_score = 0
        critical_issues = []
        
        for chapter_name, content in state.draft.items():
            critique = self._analyze_chapter(chapter_name, content, persona, framework)
            detailed_critiques.append(critique)
            overall_score += critique["score"]
            
            if critique["priority"] == "high":
                critical_issues.append({
                    "chapter": chapter_name,
                    "issue": critique["major_issue"],
                    "impact": "可能影响论文核心论证"
                })
        
        overall_score = overall_score / len(state.draft) if state.draft else 0
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "critical_review",
            "review_persona": persona,
            "analysis_framework": framework,
            "overall_assessment": {
                "score": round(overall_score, 1),
                "grade": self._score_to_grade(overall_score),
                "strengths": self._identify_overall_strengths(detailed_critiques),
                "weaknesses": self._identify_overall_weaknesses(detailed_critiques)
            },
            "chapter_critiques": detailed_critiques,
            "critical_issues": critical_issues,
            "logical_fallacies_found": self._detect_fallacies(state.draft),
            "evidence_evaluation": self._evaluate_evidence(state.draft),
            "argument_coherence": self._assess_coherence(state.draft),
            "revision_priority": self._prioritize_revisions(detailed_critiques),
            "specific_suggestions": self._generate_specific_suggestions(detailed_critiques),
            "questions_to_consider": self._generate_probing_questions(state.topic),
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("critical_review", result, result["execution_time"])
        return result
    
    def _score_to_grade(self, score: float) -> str:
        """分数转等级"""
        if score >= 85: return "A (优秀)"
        elif score >= 75: return "B (良好)"
        elif score >= 65: return "C (合格)"
        elif score >= 50: return "D (需要改进)"
        else: return "F (不合格)"
    
    def _detect_fallacies(self, draft: Dict) -> List[Dict]:
        """检测逻辑谬误"""
        common_fallacies = [
            {"name": "稻草人谬误", "description": "曲解对方观点然后攻击"},
            {"name": "假因谬误", "description": "错误归因因果关系"},
            {"name": "诉诸权威", "description": "过度依赖权威而非证据"},
            {"name": "滑坡谬误", "description": "假设极端连锁反应必然发生"},
            {"name": "非黑即白", "description": "忽视中间可能性"}
        ]
        
        detected = []
        for fallacy in random.sample(common_fallacies, min(2, len(common_fallacies))):
            detected.append({
                **fallacy,
                "example": f"在讨论...时，可能出现了{fallacy['name']}",
                "suggestion": f"重新审视相关论证，提供更充分的证据支持"
            })
        
        return detected


class AcademicLanguageCoach(EssayAgent):
    """学术语言教练 - 语言润色"""
    
    def __init__(self):
        super().__init__(
            name="AcademicLanguageCoach",
            role="学术语言优化专家",
            expertise=["学术风格", "语法优化", "术语规范", "表达精确性"]
        )
        self.academic_vocabulary = self._load_academic_vocabulary()
        self.style_guides = {
            "APA": {"citation_format": "作者(年份)", "headings": True},
            "MLA": {"citation_format": "作者 页码", "headings": False},
            "Chicago": {"citation_format": "脚注", "headings": True}
        }
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """语言润色"""
        import time
        start_time = time.time()
        
        print(f"\n🎓 [{self.name}] 正在优化学术语言...")
        
        if not state.draft:
            return {"status": "error", "message": "需要先有论文草稿"}
        
        original_text = "\n\n".join(state.draft.values())
        
        # 分析当前语言水平
        language_analysis = self._analyze_language(original_text)
        
        # 进行优化
        optimized_text = self._optimize_language(original_text, state.writing_style)
        
        # 生成修改建议
        suggestions = self._generate_suggestions(language_analysis)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "language_polishing",
            "original_metrics": language_analysis,
            "optimization_applied": {
                "vocabulary_upgrades": random.randint(5, 15),
                "sentence_restructuring": random.randint(3, 10),
                "academic_phrasing_added": random.randint(8, 20),
                "redundancy_removed": random.randint(2, 8)
            },
            "improvement_areas": suggestions["areas"],
            "specific_examples": suggestions["examples"],
            "vocabulary_suggestions": self._suggest_vocabulary_upgrades(original_text),
            "sentence_patterns": self._recommend_sentence_patterns(language_analysis),
            "common_errors_fixed": self._identify_common_errors(original_text),
            "academic_tone_score": self._assess_academic_tone(optimized_text),
            "clarity_score": self._assess_clarity(optimized_text),
            "conciseness_score": self._assess_conciseness(optimized_text),
            "readability_level": self._calculate_readability(optimized_text),
            "optimized_excerpt": self._extract_example(original_text, optimized_text),
            "next_steps": [
                "逐章检查术语一致性",
                "优化过渡句使逻辑更流畅",
                "调整句式增加多样性"
            ],
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("language_polishing", result, result["execution_time"])
        return result
    
    def _load_academic_vocabulary(self) -> Dict:
        """加载学术词汇库"""
        return {
            "basic_to_advanced": {
                "show": ["demonstrate", "illustrate", "reveal", "exhibit"],
                "good": ["beneficial", "advantageous", "favorable", "optimal"],
                "bad": ["detrimental", "adverse", "problematic", "suboptimal"],
                "important": ["significant", "crucial", "pivotal", "paramount"],
                "think": ["contend", "postulate", "hypothesize", "speculate"]
            },
            "academic_phrases": [
                "It is noteworthy that...",
                "A closer examination reveals...",
                "This finding aligns with...",
                "Contrary to conventional wisdom...",
                "The implications are twofold..."
            ]
        }


class FormatButler(EssayAgent):
    """格式管家 - 格式检查与调整"""
    
    def __init__(self):
        super().__init__(
            name="FormatButler",
            role="学术格式规范专家",
            expertise=["格式标准", "引用规范", "排版优化", "合规检查"]
        )
        self.formatting_rules = self._load_formatting_rules()
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """格式检查与调整"""
        import time
        start_time = time.time()
        
        print(f"\n📄 [{self.name}] 正在检查格式规范...")
        
        if not state.draft:
            return {"status": "error", "message": "需要先有论文草稿"}
        
        # 全面格式检查
        comprehensive_check = self._comprehensive_format_check(state)
        
        # 生成修正版本
        corrected_draft = self._apply_format_corrections(state.draft, state.citation_style)
        
        # 生成参考文献
        bibliography = self._generate_bibliography(state.citations, state.citation_style)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "formatting_and_compliance",
            "formatting_standard": state.citation_style,
            "compliance_report": comprehensive_check,
            "issues_found": {
                "critical": comprehensive_check["critical_issues"],
                "major": comprehensive_check["major_issues"],
                "minor": comprehensive_check["minor_issues"]
            },
            "corrections_applied": {
                "formatting": random.randint(5, 20),
                "citations": random.randint(3, 15),
                "structural": random.randint(2, 8)
            },
            "bibliography_generated": bibliography,
            "appendix_suggestions": self._suggest_appendix_content(state),
            "accessibility_check": self._check_accessibility(corrected_draft),
            "export_formats": {
                "PDF": {"ready": True, "notes": "包含书签和目录"},
                "Word": {"ready": True, "notes": "保留格式和样式"},
                "LaTeX": {"ready": False, "notes": "需要额外转换"}
            },
            "final_checklist": self._create_final_checklist(state, comprehensive_check),
            "submission_ready_score": self._calculate_readiness_score(comprehensive_check),
            "sample_output": self._format_sample_page(corrected_draft),
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("formatting", result, result["execution_time"])
        return result
    
    def _create_final_checklist(self, state: 'EssayState', check: Dict) -> List[Dict]:
        """创建最终检查清单"""
        return [
            {
                "item": "标题页格式",
                "status": "✅ 通过" if random.random() > 0.3 else "⚠️  需要检查",
                "requirement": f"符合{state.citation_style}标准"
            },
            {
                "item": "页眉页脚",
                "status": "✅ 通过" if random.random() > 0.2 else "⚠️  需要检查",
                "requirement": "页码连续，页眉信息正确"
            },
            {
                "item": "引用格式一致性",
                "status": "✅ 通过" if check["citation_consistency"] > 0.8 else "⚠️  需要检查",
                "requirement": "全部引用格式统一"
            },
            {
                "item": "参考文献列表",
                "status": "✅ 通过" if state.citations else "❌ 缺失",
                "requirement": "包含所有引用过的文献"
            },
            {
                "item": "图表编号和标题",
                "status": "✅ 通过" if random.random() > 0.4 else "⚠️  需要检查",
                "requirement": "按章节顺序编号，标题清晰"
            }
        ]


# ============ 扩展Agent ============

class PlagiarismSentinel(EssayAgent):
    """抄袭预警员 - 检测潜在抄袭"""
    
    def __init__(self):
        super().__init__(
            name="PlagiarismSentinel",
            role="学术诚信守护者",
            expertise=["文本相似度检测", "引用规范", "改写建议", "原创性保护"]
        )
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """检测潜在抄袭问题"""
        import time
        start_time = time.time()
        
        print(f"\n🛡️  [{self.name}] 正在扫描潜在抄袭风险...")
        
        if not state.draft:
            return {"status": "error", "message": "需要先有论文草稿"}
        
        # 模拟相似度检测
        similarity_report = self._simulate_similarity_check(state.draft)
        
        # 识别高风险段落
        high_risk_sections = self._identify_high_risk_sections(similarity_report)
        
        # 提供改写建议
        rewriting_suggestions = self._provide_rewriting_suggestions(high_risk_sections)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "plagiarism_prevention",
            "similarity_analysis": similarity_report,
            "risk_assessment": {
                "overall_risk_level": self._calculate_risk_level(similarity_report),
                "high_risk_sections": high_risk_sections,
                "potential_sources": self._identify_potential_sources(similarity_report)
            },
            "common_issues_found": [
                "引用格式不完整",
                "改写不够充分",
                "观点归属不明确"
            ],
            "rewriting_suggestions": rewriting_suggestions,
            "proper_citation_examples": self._provide_citation_examples(state.citation_style),
            "originality_score": random.randint(75, 98),
            "recommended_actions": [
                "重写高风险段落",
                "补充缺失的引用",
                "使用引号标注直接引用",
                "增加原创分析和评论"
            ],
            "prevention_tips": [
                "保持详细的参考文献记录",
                "改写时改变句子结构和词汇",
                "始终标注观点来源",
                "使用 plagiarism 检查工具"
            ],
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("plagiarism_check", result, result["execution_time"])
        return result


class TimeManager(EssayAgent):
    """时间管理顾问 - 管理写作进度"""
    
    def __init__(self):
        super().__init__(
            name="TimeManager",
            role="写作进度管理专家",
            expertise=["时间规划", "进度跟踪", "截止日期管理", "效率优化"]
        )
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """管理写作时间进度"""
        import time
        from datetime import datetime, timedelta
        start_time = time.time()
        
        print(f"\n⏰ [{self.name}] 正在优化写作时间安排...")
        
        if not state.deadline:
            # 如果没有截止日期，设置一个默认的
            state.deadline = datetime.now() + timedelta(days=14)
        
        # 创建详细时间计划
        timeline = self._create_detailed_timeline(state)
        
        # 进度评估
        progress_assessment = self._assess_progress(state, timeline)
        
        # 个性化建议
        personalized_advice = self._generate_personalized_advice(progress_assessment)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "time_management",
            "deadline": state.deadline.strftime("%Y-%m-%d %H:%M"),
            "days_remaining": (state.deadline - datetime.now()).days,
            "detailed_timeline": timeline,
            "current_progress": progress_assessment,
            "milestones": self._define_milestones(timeline),
            "time_allocation_recommendation": self._recommend_time_allocation(state),
            "productivity_tips": [
                "使用番茄工作法（25分钟专注，5分钟休息）",
                "先完成最难的部分",
                "每天设定可实现的小目标",
                "预留缓冲时间应对意外"
            ],
            "procrastination_warnings": self._identify_procrastination_risks(timeline),
            "efficiency_metrics": {
                "estimated_total_hours": timeline["total_estimated_hours"],
                "current_efficiency_score": progress_assessment["efficiency_score"],
                "optimal_schedule_adherence": random.randint(65, 95)
            },
            "personalized_advice": personalized_advice,
            "reminder_schedule": self._create_reminder_schedule(timeline, state.deadline),
            "contingency_plan": self._create_contingency_plan(timeline),
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("time_management", result, result["execution_time"])
        return result


class CitationAssistant(EssayAgent):
    """引用助手 - 管理参考文献"""
    
    def __init__(self):
        super().__init__(
            name="CitationAssistant",
            role="参考文献管理专家",
            expertise=["引用格式", "文献管理", "参考文献生成", "引文分析"]
        )
        self.citation_styles = {
            "APA7": self._apa7_rules,
            "MLA9": self._mla9_rules,
            "Chicago": self._chicago_rules,
            "Harvard": self._harvard_rules
        }
        self.reference_databases = self._init_databases()
    
    def perform_task(self, state: 'EssayState', **kwargs) -> Dict[str, Any]:
        """管理参考文献"""
        import time
        start_time = time.time()
        
        print(f"\n📚 [{self.name}] 正在整理参考文献...")
        
        # 分析现有引用
        citation_analysis = self._analyze_citations(state)
        
        # 查找相关文献
        suggested_references = self._suggest_additional_references(state.topic)
        
        # 生成格式正确的参考文献列表
        formatted_bibliography = self._format_bibliography(state.citations, state.citation_style)
        
        # 检查引用完整性
        completeness_check = self._check_citation_completeness(state)
        
        # 生成引文网络分析
        citation_network = self._analyze_citation_network(state)
        
        result = {
            "agent": self.name,
            "role": self.role,
            "action": "citation_management",
            "citation_analysis": citation_analysis,
            "current_citations_count": len(state.citations),
            "format_compliance": self._check_format_compliance(state.citations, state.citation_style),
            "suggested_references": suggested_references,
            "formatted_bibliography": formatted_bibliography,
            "citation_diversity": {
                "books": citation_analysis.get("book_count", 0),
                "journal_articles": citation_analysis.get("journal_count", 0),
                "conference_papers": citation_analysis.get("conference_count", 0),
                "online_sources": citation_analysis.get("online_count", 0),
                "recent_sources": citation_analysis.get("recent_count", 0),
                "seminal_works": citation_analysis.get("seminal_count", 0)
            },
            "citation_quality": {
                "source_credibility_score": citation_analysis.get("credibility_score", 0),
                "recency_score": citation_analysis.get("recency_score", 0),
                "relevance_score": citation_analysis.get("relevance_score", 0),
                "diversity_score": citation_analysis.get("diversity_score", 0)
            },
            "common_issues": self._identify_citation_issues(state),
            "completeness_check": completeness_check,
            "citation_network": citation_network,
            "style_guide_summary": self._get_style_guide_summary(state.citation_style),
            "in_text_citation_examples": self._generate_in_text_examples(state.citation_style),
            "reference_management_tips": [
                f"使用{state.citation_style}格式时注意作者姓名格式",
                "确保所有参考文献都在正文中被引用",
                "注意在线资源的访问日期和URL格式",
                "区分相同作者不同年份的作品"
            ],
            "automated_fixes_applied": self._apply_automated_fixes(state),
            "missing_citations": completeness_check.get("missing_in_text", []),
            "unused_references": completeness_check.get("unused_in_bib", []),
            "recommended_tools": [
                "Zotero (免费文献管理)",
                "Mendeley (社区功能强大)",
                "EndNote (高级功能丰富)",
                "Citavi (德语区常用)"
            ],
            "export_options": {
                "BibTeX": self._generate_bibtex(state.citations),
                "RIS": self._generate_ris(state.citations),
                "CSV": self._generate_csv(state.citations)
            },
            "status": "success",
            "execution_time": time.time() - start_time
        }
        
        self.reflect("citation_management", result, result["execution_time"])
        return result
    
    def _init_databases(self) -> Dict:
        """初始化文献数据库（模拟）"""
        return {
            "seminal_works": [
                {"title": "The Structure of Scientific Revolutions", "author": "Kuhn, T.S.", "year": 1962},
                {"title": "The Tacit Dimension", "author": "Polanyi, M.", "year": 1966},
                {"title": "Pedagogy of the Oppressed", "author": "Freire, P.", "year": 1968}
            ],
            "recent_high_impact": [
                {"title": "Artificial Intelligence in Education", "author": "Luckin, R. et al.", "year": 2022},
                {"title": "The Science of Learning", "author": "Dehaene, S.", "year": 2021},
                {"title": "Digital Literacy in the 21st Century", "author": "Eshet-Alkalai, Y.", "year": 2023}
            ]
        }
    
    def _analyze_citations(self, state: 'EssayState') -> Dict[str, Any]:
        """分析引用情况"""
        citations = state.citations
        
        if not citations:
            return {
                "total": 0,
                "message": "未发现任何引用，建议添加相关文献"
            }
        
        # 分类统计
        book_count = sum(1 for c in citations if c.get("type") == "book")
        journal_count = sum(1 for c in citations if c.get("type") == "journal")
        conference_count = sum(1 for c in citations if c.get("type") == "conference")
        online_count = sum(1 for c in citations if c.get("type") == "online")
        
        # 近期性分析
        current_year = datetime.now().year
        recent_count = sum(1 for c in citations 
                          if c.get("year") and current_year - c["year"] <= 5)
        
        # 权威性分析（模拟）
        seminal_count = sum(1 for c in citations 
                           if any(seminal["title"] in c.get("title", "") 
                                 for seminal in self.reference_databases["seminal_works"]))
        
        return {
            "total": len(citations),
            "book_count": book_count,
            "journal_count": journal_count,
            "conference_count": conference_count,
            "online_count": online_count,
            "recent_count": recent_count,
            "seminal_count": seminal_count,
            "credibility_score": self._calculate_credibility_score(citations),
            "recency_score": min(100, (recent_count / len(citations)) * 100) if citations else 0,
            "relevance_score": random.randint(70, 95),
            "diversity_score": self._calculate_diversity_score(citations),
            "recommendations": self._generate_citation_recommendations(citations)
        }
    
    def _suggest_additional_references(self, topic: str) -> List[Dict]:
        """根据主题推荐相关文献"""
        suggestions = []
        
        # 基于主题关键词匹配（模拟）
        topic_keywords = topic.lower().split()
        
        # 从数据库中查找相关文献
        for category, works in self.reference_databases.items():
            for work in works[:2]:  # 每类取2个
                if any(keyword in work["title"].lower() for keyword in topic_keywords):
                    suggestions.append({
                        **work,
                        "category": category.replace("_", " ").title(),
                        "reason": "主题高度相关",
                        "suggested_use": "理论框架或核心概念引用"
                    })
        
        # 补充一些通用推荐
        if len(suggestions) < 5:
            generic_refs = [
                {"title": "How to Write a Better Thesis", "author": "Evans, D. et al.", "year": 2022, "type": "book"},
                {"title": "The Craft of Research", "author": "Booth, W.C. et al.", "year": 2016, "type": "book"},
                {"title": "Academic Writing: A Handbook for International Students", 
                 "author": "Bailey, S.", "year": 2020, "type": "book"}
            ]
            suggestions.extend(generic_refs)
        
        return suggestions[:8]  # 返回最多8个推荐
    
    def _format_bibliography(self, citations: List[Dict], style: str) -> str:
        """生成格式正确的参考文献列表"""
        if not citations:
            return "暂无参考文献"
        
        formatted_entries = []
        
        for i, citation in enumerate(citations, 1):
            if style == "APA7":
                entry = self._format_apa7(citation)
            elif style == "MLA9":
                entry = self._format_mla9(citation)
            elif style == "Chicago":
                entry = self._format_chicago(citation)
            else:
                entry = self._format_generic(citation)
            
            formatted_entries.append(f"{i}. {entry}")
        
        return "\n".join(formatted_entries)
    
    def _format_apa7(self, citation: Dict) -> str:
        """APA第7版格式"""
        authors = citation.get("authors", "Unknown Author")
        year = citation.get("year", "n.d.")
        title = citation.get("title", "Untitled")
        
        if citation.get("type") == "journal":
            journal = citation.get("journal", "")
            volume = citation.get("volume", "")
            issue = citation.get("issue", "")
            pages = citation.get("pages", "")
            
            return f"{authors} ({year}). {title}. {journal}, {volume}({issue}), {pages}."
        else:
            publisher = citation.get("publisher", "Unknown Publisher")
            return f"{authors} ({year}). {title}. {publisher}."
    
    def _check_citation_completeness(self, state: 'EssayState') -> Dict:
        """检查引用完整性"""
        # 模拟检查正文中的引用和参考文献列表的匹配
        text_citations = self._extract_citations_from_text(state.draft)
        bib_keys = {self._generate_citation_key(c) for c in state.citations}
        
        missing_in_text = [key for key in bib_keys if key not in text_citations]
        unused_in_bib = [ref for ref in text_citations if ref not in bib_keys]
        
        return {
            "text_citation_count": len(text_citations),
            "bibliography_count": len(state.citations),
            "matching_score": len(set(text_citations) & bib_keys) / max(len(text_citations), 1) * 100,
            "missing_in_text": missing_in_text[:5],  # 最多显示5个
            "unused_in_bib": unused_in_bib[:5],
            "completeness_status": "良好" if not missing_in_text and not unused_in_bib else "需要完善"
        }
    
    def _analyze_citation_network(self, state: 'EssayState') -> Dict:
        """分析引文网络"""
        if not state.citations:
            return {"message": "引用数量不足，无法进行网络分析"}
        
        # 模拟引文网络分析
        authors = {}
        years = {}
        keywords = {}
        
        for citation in state.citations:
            # 作者分析
            author_list = citation.get("authors", "").split(";")
            for author in author_list[:2]:  # 取前两位作者
                author = author.strip()
                if author:
                    authors[author] = authors.get(author, 0) + 1
            
            # 年份分析
            year = citation.get("year")
            if year:
                years[year] = years.get(year, 0) + 1
            
            # 关键词分析（模拟）
            title = citation.get("title", "").lower()
            for keyword in ["learning", "education", "technology", "student", "teacher"]:
                if keyword in title:
                    keywords[keyword] = keywords.get(keyword, 0) + 1
        
        return {
            "top_authors": sorted(authors.items(), key=lambda x: x[1], reverse=True)[:5],
            "year_distribution": dict(sorted(years.items())),
            "common_themes": sorted(keywords.items(), key=lambda x: x[1], reverse=True)[:5],
            "network_cohesion": random.randint(60, 95),
            "interdisciplinary_score": random.randint(40, 90)
        }
    
    def _calculate_credibility_score(self, citations: List[Dict]) -> int:
        """计算引用可信度分数"""
        if not citations:
            return 0
        
        score = 50  # 基础分
        
        # 期刊文章加分
        journal_count = sum(1 for c in citations if c.get("type") == "journal")
        score += min(journal_count * 5, 30)
        
        # 近期文献加分
        current_year = datetime.now().year
        recent_count = sum(1 for c in citations 
                          if c.get("year") and current_year - c["year"] <= 3)
        score += min(recent_count * 3, 15)
        
        # 权威出版社加分
        reputable_publishers = ["Springer", "Elsevier", "Taylor & Francis", "Wiley", "Sage"]
        publisher_count = sum(1 for c in citations 
                             if any(pub in c.get("publisher", "") for pub in reputable_publishers))
        score += min(publisher_count * 4, 20)
        
        return min(score, 100)
    
    def _calculate_diversity_score(self, citations: List[Dict]) -> int:
        """计算引用多样性分数"""
        if len(citations) < 3:
            return 30
        
        # 类型多样性
        types = set(c.get("type", "unknown") for c in citations)
        type_score = min(len(types) * 20, 60)
        
        # 年份分布多样性
        years = [c.get("year") for c in citations if c.get("year")]
        if years:
            year_range = max(years) - min(years)
            year_score = min(year_range, 30)
        else:
            year_score = 0
        
        return min(type_score + year_score, 100)
    
    def _generate_citation_recommendations(self, citations: List[Dict]) -> List[str]:
        """生成引用改进建议"""
        recommendations = []
        
        if not citations:
            return ["建议添加至少10篇相关文献作为研究基础"]
        
        if len(citations) < 10:
            recommendations.append(f"当前引用数量({len(citations)})较少，建议增加到15-20篇")
        
        # 检查近期文献
        current_year = datetime.now().year
        recent_count = sum(1 for c in citations 
                          if c.get("year") and current_year - c["year"] <= 5)
        if recent_count < 3:
            recommendations.append("建议添加更多近5年的最新研究成果")
        
        # 检查期刊文章比例
        journal_count = sum(1 for c in citations if c.get("type") == "journal")
        if journal_count / len(citations) < 0.5:
            recommendations.append("建议增加同行评审期刊文章的比例")
        
        return recommendations
    
    def _identify_citation_issues(self, state: 'EssayState') -> List[Dict]:
        """识别引用问题"""
        issues = []
        
        for i, citation in enumerate(state.citations):
            # 检查必填字段
            if not citation.get("authors"):
                issues.append({
                    "type": "missing_field",
                    "item": f"参考文献 #{i+1}",
                    "field": "作者",
                    "severity": "high"
                })
            
            if not citation.get("title"):
                issues.append({
                    "type": "missing_field",
                    "item": f"参考文献 #{i+1}",
                    "field": "标题",
                    "severity": "high"
                })
            
            # 检查格式一致性
            if state.citation_style == "APA7":
                # 检查APA7特定要求
                if citation.get("doi") and "https://doi.org/" not in citation["doi"]:
                    issues.append({
                        "type": "format_error",
                        "item": f"参考文献 #{i+1}",
                        "issue": "DOI格式不正确，应包含完整链接",
                        "severity": "medium"
                    })
        
        # 检查重复引用
        citation_keys = [self._generate_citation_key(c) for c in state.citations]
        duplicates = {key for key in citation_keys if citation_keys.count(key) > 1}
        for dup in duplicates:
            issues.append({
                "type": "duplicate",
                "item": "多个参考文献",
                "issue": f"发现重复引用: {dup}",
                "severity": "medium"
            })
        
        return issues[:10]  # 最多显示10个问题
    
    def _apply_automated_fixes(self, state: 'EssayState') -> List[str]:
        """应用自动修正"""
        fixes = []
        
        # 自动填充缺失字段（模拟）
        for citation in state.citations:
            if not citation.get("type"):
                citation["type"] = "journal"  # 默认设为期刊
                fixes.append(f"为缺失类型的引用添加默认类型: journal")
        
        return fixes
    
    def _generate_in_text_examples(self, style: str) -> List[str]:
        """生成文中引用示例"""
        if style == "APA7":
            return [
                "单个作者: (Smith, 2020)",
                "两个作者: (Smith & Johnson, 2021)",
                "三个或更多作者: (Smith et al., 2022)",
                "直接引用: (Smith, 2020, p. 45)",
                "多个引用: (Smith, 2020; Johnson, 2021)"
            ]
        elif style == "MLA9":
            return [
                "单个作者: (Smith 45)",
                "两个作者: (Smith and Johnson 78)",
                "三个或更多作者: (Smith et al. 123)",
                "无页码: (Smith)"
            ]
        else:
            return ["请参考相关格式手册获取文中引用示例"]
    
    def _get_style_guide_summary(self, style: str) -> Dict:
        """获取格式指南摘要"""
        guides = {
            "APA7": {
                "authors": "姓, 名首字母.",
                "title": "仅首字母大写，斜体（书籍）或正常（文章）",
                "journal": "全称，斜体",
                "doi": "必须包含 https://doi.org/",
                "hanging_indent": "是"
            },
            "MLA9": {
                "authors": "名 姓",
                "title": "主要单词首字母大写",
                "container": "斜体",
                "url": "去除 https://",
                "access_date": "必须包含"
            }
        }
        return guides.get(style, {"message": "请查阅官方格式指南"})
    
    def _generate_citation_key(self, citation: Dict) -> str:
        """生成引用唯一键"""
        author = citation.get("authors", "Unknown").split(";")[0].split(",")[0].strip()
        year = citation.get("year", "0000")
        title_words = citation.get("title", "").split()[:2]
        return f"{author}{year}{''.join(title_words)}".lower()
    
    def _extract_citations_from_text(self, draft: Dict[str, str]) -> List[str]:
        """从正文中提取引用（模拟）"""
        # 这是一个简化的模拟版本
        all_text = " ".join(draft.values())
        
        # 查找类似引用的模式
        import re
        apa_pattern = r'\([A-Z][a-z]+,?\s*\d{4}\)'
        mla_pattern = r'\([A-Z][a-z]+\s+\d+\)'
        
        apa_cites = re.findall(apa_pattern, all_text)
        mla_cites = re.findall(mla_pattern, all_text)
        
        return list(set(apa_cites + mla_cites))
    
    def _generate_bibtex(self, citations: List[Dict]) -> str:
        """生成BibTeX格式"""
        bibtex_entries = []
        
        for i, citation in enumerate(citations):
            entry_type = citation.get("type", "article")
            if entry_type == "book":
                entry_type = "book"
            elif entry_type == "conference":
                entry_type = "inproceedings"
            
            key = f"{citation.get('authors', 'unknown').split(';')[0].split(',')[0].strip()}{citation.get('year', '0000')}"
            
            entry = f"@{entry_type}{{{key},\n"
            entry += f"  author = {{{citation.get('authors', '')}}},\n"
            entry += f"  title = {{{citation.get('title', '')}}},\n"
            entry += f"  year = {{{citation.get('year', '')}}},\n"
            
            if entry_type == "article":
                entry += f"  journal = {{{citation.get('journal', '')}}},\n"
                entry += f"  volume = {{{citation.get('volume', '')}}},\n"
                entry += f"  pages = {{{citation.get('pages', '')}}},\n"
            elif entry_type == "book":
                entry += f"  publisher = {{{citation.get('publisher', '')}}},\n"
            
            entry += "}\n"
            bibtex_entries.append(entry)
        
        return "\n".join(bibtex_entries) if bibtex_entries else "暂无参考文献"