"""Enhanced data models for v2 configuration format."""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class AnswerOption:
    """答案选项（单语言）"""
    value: str
    label: str
    description: str = ""
    score_impact: float = 0.0

    @classmethod
    def from_dict(cls, data: Dict[str, Any], language: str = 'zh') -> 'AnswerOption':
        """从字典创建答案选项，根据语言提取对应字段"""
        label = data.get('label_zh' if language == 'zh' else 'label', data.get('label', ''))
        description = data.get('description_zh' if language == 'zh' else 'description', data.get('description', ''))

        return cls(
            value=data['value'],
            label=label,
            description=description,
            score_impact=data.get('score_impact', 0.0)
        )


@dataclass
class AssessmentQuestion:
    """评估问题（单语言）"""
    question: str
    explanation: str = ""  # 问题解读
    hints: List[str] = field(default_factory=list)  # 回答提示
    answer_options: List[AnswerOption] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: Dict[str, Any], language: str = 'zh') -> 'AssessmentQuestion':
        """从字典创建问题对象，根据语言提取对应字段"""
        question = data.get('question_zh' if language == 'zh' else 'question', data.get('question', ''))
        explanation = data.get('explanation', '')
        hints = data.get('hints', [])
        answer_options = [
            AnswerOption.from_dict(opt, language) for opt in data.get('answer_options', [])
        ]
        return cls(
            question=question,
            explanation=explanation,
            hints=hints,
            answer_options=answer_options
        )


@dataclass
class SecurityRisk:
    """安全风险（单语言）"""
    id: str
    name: str
    severity: str
    description: str
    examples: List[str]
    impact: List[str]
    mitigation: List[str]
    assessment_questions: List[AssessmentQuestion]
    category: Optional[str] = None
    enabled: bool = True

    @classmethod
    def from_dict(cls, data: Dict[str, Any], language: str = 'zh') -> 'SecurityRisk':
        """从字典创建风险对象，根据语言提取对应字段"""
        # 提取本地化字段
        name = data.get('name_zh' if language == 'zh' else 'name', data.get('name', ''))
        description = data.get('description_zh' if language == 'zh' else 'description', data.get('description', ''))

        # 解析问题列表
        questions = []
        raw_questions = data.get('assessment_questions', [])

        for q in raw_questions:
            if isinstance(q, str):
                # v1格式：字符串（向后兼容）
                questions.append(AssessmentQuestion(
                    question=q,
                    answer_options=[]
                ))
            elif isinstance(q, dict):
                # v2格式：字典
                questions.append(AssessmentQuestion.from_dict(q, language))

        return cls(
            id=data['id'],
            name=name,
            severity=data['severity'],
            description=description,
            examples=data.get('examples', []),
            impact=data.get('impact', []),
            mitigation=data.get('mitigation', []),
            assessment_questions=questions,
            category=data.get('category'),
            enabled=data.get('enabled', True)
        )
