"""Knowledge base management for LLM security risks and frameworks."""

import json
from pathlib import Path
from typing import Dict, List, Any
from .models import SecurityRisk, AssessmentQuestion, AnswerOption


class KnowledgeBase:
    """Manages security knowledge base."""

    def __init__(self, knowledge_dir: Path = None, language: str = 'zh'):
        if knowledge_dir is None:
            # 根据语言选择对应的目录
            knowledge_dir = Path(__file__).parent.parent / "knowledge" / language
        self.knowledge_dir = knowledge_dir
        self.language = language
        self.owasp_risks: List[SecurityRisk] = []
        self.agent_risks: List[SecurityRisk] = []
        self.extended_risks: List[SecurityRisk] = []
        self.custom_risks: List[SecurityRisk] = []
        self.audit_framework: Dict[str, Any] = {}
        self._load_knowledge()

    def _load_knowledge(self):
        """Load all knowledge base files (language-specific)."""
        # Load OWASP LLM Top 10 (单语言版本)
        owasp_path = self.knowledge_dir / "owasp_llm_top10.json"
        if owasp_path.exists():
            with open(owasp_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.owasp_risks = [
                    SecurityRisk.from_dict(risk, self.language) for risk in data['risks']
                ]

        # Load AI Agent risks (单语言版本)
        agent_path = self.knowledge_dir / "ai_agent_risks.json"
        if agent_path.exists():
            with open(agent_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.agent_risks = [
                    SecurityRisk.from_dict(risk, self.language)
                    for risk in data['agent_specific_risks']
                ]

        # Load extended risks (单语言版本)
        extended_path = self.knowledge_dir / "extended_risks.json"
        if extended_path.exists():
            with open(extended_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.extended_risks = [
                    SecurityRisk.from_dict(risk, self.language)
                    for risk in data['extended_risks']
                ]

        # Load audit framework (语言无关)
        audit_path = Path(__file__).parent.parent / "knowledge" / "audit_framework.json"
        if audit_path.exists():
            with open(audit_path, 'r', encoding='utf-8') as f:
                self.audit_framework = json.load(f)

    def load_custom_risks(self, custom_file: Path):
        """Load custom risks from file."""
        from .custom_loader import CustomRiskLoader
        custom_risks = CustomRiskLoader.load_from_file(custom_file)
        self.custom_risks.extend(custom_risks)

    def get_all_risks(self) -> List[SecurityRisk]:
        """Get all security risks including custom and extended ones."""
        return self.owasp_risks + self.agent_risks + self.extended_risks + self.custom_risks

    def get_risk_by_id(self, risk_id: str) -> SecurityRisk:
        """Get a specific risk by ID."""
        for risk in self.get_all_risks():
            if risk.id == risk_id:
                return risk
        return None

    def get_risks_by_severity(self, severity: str) -> List[SecurityRisk]:
        """Get risks filtered by severity."""
        return [
            risk for risk in self.get_all_risks()
            if risk.severity == severity
        ]

    def get_all_assessment_questions(self) -> List[Dict[str, Any]]:
        """Get all assessment questions organized by risk."""
        questions = []
        for risk in self.get_all_risks():
            questions.append({
                'risk_id': risk.id,
                'risk_name': risk.name,  # 已经是本地化的
                'severity': risk.severity,
                'questions': risk.assessment_questions
            })
        return questions

    def get_audit_phases(self) -> List[Dict[str, Any]]:
        """Get audit framework phases."""
        return self.audit_framework.get('audit_phases', [])

    def search_risks(self, keyword: str, language: str = 'en') -> List[SecurityRisk]:
        """Search risks by keyword."""
        keyword = keyword.lower()
        results = []

        for risk in self.get_all_risks():
            # Search in name and description
            if language == 'zh':
                search_text = f"{risk.name_zh} {risk.description_zh}".lower()
            else:
                search_text = f"{risk.name} {risk.description}".lower()

            if keyword in search_text:
                results.append(risk)

        return results
