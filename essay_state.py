"""
论文状态管理，类似狼人杀的GameState
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from datetime import datetime

@dataclass
class EssayState:
    """跟踪论文写作的完整状态"""
    
    # 基础信息
    topic: str = ""
    essay_type: str = "argumentative"  # argumentative, analytical, reflective, etc.
    target_length: int = 1500
    citation_style: str = "APA7"
    deadline: Optional[datetime] = None
    
    # 写作进度
    current_stage: str = "topic_exploration"  # topic_exploration, outlining, drafting, revising, finalizing
    completed_stages: List[str] = field(default_factory=list)
    
    # 内容存储
    topic_angles: List[Dict] = field(default_factory=list)  # Topic Explorer的输出
    selected_angle: Optional[Dict] = None
    outline: Dict[str, Any] = field(default_factory=dict)  # Blueprint Designer的输出
    draft: Dict[str, str] = field(default_factory=dict)  # 章节名: 内容
    revisions: List[Dict] = field(default_factory=list)  # 修订历史
    critiques: List[Dict] = field(default_factory=list)  # Devil's Advocate的批评
    
    # 格式信息
    formatting_issues: List[str] = field(default_factory=list)
    citations: List[Dict] = field(default_factory=list)
    
    # 用户偏好
    writing_style: str = "academic"
    complexity_level: str = "undergraduate"  # high_school, undergraduate, graduate
    
    def to_dict(self) -> Dict:
        """转换为字典，便于Agent读取"""
        return {
            "topic": self.topic,
            "essay_type": self.essay_type,
            "current_stage": self.current_stage,
            "selected_angle": self.selected_angle,
            "outline": self.outline,
            "progress": f"{len(self.completed_stages)}/6 stages completed",
            "word_count": sum(len(chapter) for chapter in self.draft.values()) if self.draft else 0,
            "formatting_issues": self.formatting_issues,
            "revision_count": len(self.revisions)
        }
    
    def update_stage(self, new_stage: str):
        """更新当前阶段"""
        if self.current_stage not in self.completed_stages:
            self.completed_stages.append(self.current_stage)
        self.current_stage = new_stage
    
    def add_critique(self, agent_name: str, critique: str, suggestions: List[str]):
        """添加批评意见"""
        self.critiques.append({
            "agent": agent_name,
            "timestamp": datetime.now().isoformat(),
            "critique": critique,
            "suggestions": suggestions
        })
    
    def add_revision(self, chapter: str, old_text: str, new_text: str, reason: str):
        """记录修订"""
        self.revisions.append({
            "chapter": chapter,
            "old_text": old_text[:100] + "..." if len(old_text) > 100 else old_text,
            "new_text": new_text[:100] + "..." if len(new_text) > 100 else new_text,
            "reason": reason,
            "timestamp": datetime.now().isoformat()
        })