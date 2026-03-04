"""Security assessment engine."""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime
from .knowledge_base import KnowledgeBase, SecurityRisk
from .llm_client import LLMClient


@dataclass
class AssessmentAnswer:
    """Represents an answer to an assessment question."""
    question: str
    answer: str
    risk_id: str
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class RiskAssessment:
    """Assessment result for a specific risk."""
    risk: SecurityRisk
    answers: List[AssessmentAnswer]
    score: float  # 0-100, higher is better (more secure)
    severity_level: str  # Critical, High, Medium, Low
    findings: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)
    llm_analysis: Optional[str] = None


class AssessmentEngine:
    """Engine for conducting security assessments."""

    def __init__(
        self,
        knowledge_base: KnowledgeBase,
        llm_client: Optional[LLMClient] = None,
        language: str = 'zh'
    ):
        self.kb = knowledge_base
        self.llm = llm_client
        self.language = language
        self.current_assessment: Dict[str, RiskAssessment] = {}
        self.assessment_history: List[AssessmentAnswer] = []

    def start_assessment(self, mode: str = 'comprehensive'):
        """Start a new assessment session."""
        self.current_assessment = {}
        self.assessment_history = []
        self.mode = mode

    def get_next_question(self) -> Optional[Dict[str, Any]]:
        """Get the next assessment question with v2 format support."""
        all_risks = self.kb.get_all_risks()

        # Find first risk that hasn't been fully assessed
        for risk in all_risks:
            if risk.id not in self.current_assessment:
                # Return first question for this risk
                q = risk.assessment_questions[0]
                return {
                    'risk_id': risk.id,
                    'risk_name': risk.name,  # 已经是本地化的
                    'severity': risk.severity,
                    'question_index': 0,
                    'question': q.question,  # 已经是本地化的
                    'question_obj': q,  # 传递问题对象，包含explanation和hints
                    'answer_options': q.answer_options,  # 已经是本地化的
                    'total_questions': len(risk.assessment_questions),
                    'progress': len(self.current_assessment) / len(all_risks)
                }

            # Check if current risk has more questions
            assessment = self.current_assessment[risk.id]
            answered = len(assessment.answers)
            total = len(risk.assessment_questions)

            if answered < total:
                q = risk.assessment_questions[answered]
                return {
                    'risk_id': risk.id,
                    'risk_name': risk.name,  # 已经是本地化的
                    'severity': risk.severity,
                    'question_index': answered,
                    'question': q.question,  # 已经是本地化的
                    'question_obj': q,  # 传递问题对象，包含explanation和hints
                    'answer_options': q.answer_options,  # 已经是本地化的
                    'total_questions': total,
                    'progress': (len(self.current_assessment) - 1 + answered / total) / len(all_risks)
                }

        return None  # Assessment complete

    def record_answer(
        self,
        risk_id: str,
        question: str,
        answer: str
    ):
        """Record an answer to an assessment question."""
        answer_obj = AssessmentAnswer(
            question=question,
            answer=answer,
            risk_id=risk_id
        )

        self.assessment_history.append(answer_obj)

        # Initialize or update risk assessment
        if risk_id not in self.current_assessment:
            risk = self.kb.get_risk_by_id(risk_id)
            self.current_assessment[risk_id] = RiskAssessment(
                risk=risk,
                answers=[],
                score=0.0,
                severity_level='Unknown'
            )

        self.current_assessment[risk_id].answers.append(answer_obj)

    def calculate_risk_score(self, risk_id: str) -> float:
        """Calculate security score for a specific risk (0-100)."""
        if risk_id not in self.current_assessment:
            return 0.0

        assessment = self.current_assessment[risk_id]
        answers = assessment.answers

        # Simple scoring: positive answers increase score
        positive_keywords = [
            'yes', 'implemented', 'have', 'do', 'enabled',
            '是', '有', '已实施', '已启用', '正在'
        ]
        negative_keywords = [
            'no', 'not', 'none', 'missing', 'disabled',
            '否', '没有', '未实施', '未启用', '缺少'
        ]

        score = 50.0  # Start at neutral
        for answer in answers:
            answer_lower = answer.answer.lower()

            if any(kw in answer_lower for kw in positive_keywords):
                score += 10
            elif any(kw in answer_lower for kw in negative_keywords):
                score -= 10

        # Clamp to 0-100
        return max(0.0, min(100.0, score))

    def analyze_with_llm(self, risk_id: str):
        """Use LLM to analyze a specific risk assessment."""
        if not self.llm or risk_id not in self.current_assessment:
            return

        assessment = self.current_assessment[risk_id]
        risk = assessment.risk

        # Prepare context
        risk_context = {
            'id': risk.id,
            'name': risk.name,
            'name_zh': risk.name_zh,
            'severity': risk.severity,
            'description': risk.description,
            'description_zh': risk.description_zh
        }

        user_answers = {
            ans.question: ans.answer
            for ans in assessment.answers
        }

        # Get LLM analysis
        analysis = self.llm.analyze_risk(
            risk_context,
            user_answers,
            self.language
        )

        assessment.llm_analysis = analysis

    def finalize_assessment(self) -> Dict[str, Any]:
        """Finalize and generate assessment report."""
        # Calculate scores for all risks
        for risk_id in self.current_assessment:
            assessment = self.current_assessment[risk_id]
            assessment.score = self.calculate_risk_score(risk_id)

            # Determine severity based on score and risk severity
            if assessment.score < 40:
                assessment.severity_level = 'Critical'
            elif assessment.score < 60:
                assessment.severity_level = 'High'
            elif assessment.score < 80:
                assessment.severity_level = 'Medium'
            else:
                assessment.severity_level = 'Low'

            # Analyze with LLM if available
            if self.llm:
                self.analyze_with_llm(risk_id)

        # Generate summary
        summary = self._generate_summary()

        return {
            'timestamp': datetime.now().isoformat(),
            'language': self.language,
            'mode': self.mode,
            'summary': summary,
            'assessments': {
                risk_id: self._serialize_assessment(assessment)
                for risk_id, assessment in self.current_assessment.items()
            }
        }

    def _generate_summary(self) -> Dict[str, Any]:
        """Generate assessment summary."""
        total_risks = len(self.current_assessment)
        avg_score = sum(
            a.score for a in self.current_assessment.values()
        ) / total_risks if total_risks > 0 else 0

        severity_counts = {
            'Critical': 0,
            'High': 0,
            'Medium': 0,
            'Low': 0
        }

        for assessment in self.current_assessment.values():
            severity_counts[assessment.severity_level] += 1

        return {
            'total_risks_assessed': total_risks,
            'average_security_score': round(avg_score, 2),
            'severity_distribution': severity_counts,
            'overall_posture': self._determine_posture(avg_score)
        }

    def _determine_posture(self, avg_score: float) -> str:
        """Determine overall security posture."""
        if avg_score >= 80:
            return 'Strong' if self.language == 'en' else '良好'
        elif avg_score >= 60:
            return 'Moderate' if self.language == 'en' else '中等'
        elif avg_score >= 40:
            return 'Weak' if self.language == 'en' else '较弱'
        else:
            return 'Critical' if self.language == 'en' else '危急'

    def _serialize_assessment(
        self,
        assessment: RiskAssessment
    ) -> Dict[str, Any]:
        """Serialize assessment to dict."""
        return {
            'risk_id': assessment.risk.id,
            'risk_name': assessment.risk.name_zh if self.language == 'zh' else assessment.risk.name,
            'severity': assessment.risk.severity,
            'score': assessment.score,
            'severity_level': assessment.severity_level,
            'answers': [
                {
                    'question': ans.question,
                    'answer': ans.answer,
                    'timestamp': ans.timestamp.isoformat()
                }
                for ans in assessment.answers
            ],
            'llm_analysis': assessment.llm_analysis,
            'findings': assessment.findings,
            'recommendations': assessment.recommendations
        }
