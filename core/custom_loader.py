"""Custom risk loader for extensibility."""

import yaml
import json
from pathlib import Path
from typing import List, Dict, Any
from .knowledge_base import SecurityRisk


class CustomRiskLoader:
    """Loads custom risk definitions from configuration files."""

    @staticmethod
    def load_from_file(file_path: Path) -> List[SecurityRisk]:
        """Load custom risks from YAML or JSON file."""
        if file_path.suffix in ['.yaml', '.yml']:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
        elif file_path.suffix == '.json':
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            raise ValueError(f"Unsupported file format: {file_path.suffix}")

        return CustomRiskLoader._parse_risks(data)

    @staticmethod
    def _parse_risks(data: Dict[str, Any]) -> List[SecurityRisk]:
        """Parse risk data into SecurityRisk objects."""
        risks = []

        custom_risks = data.get('custom_risks', [])
        for risk_data in custom_risks:
            # Skip disabled risks
            if not risk_data.get('enabled', True):
                continue

            # Extract assessment questions
            questions = []
            for q in risk_data.get('assessment_questions', []):
                if isinstance(q, str):
                    questions.append(q)
                elif isinstance(q, dict):
                    # Support both 'question' and 'question_zh'
                    lang_key = 'question_zh' if 'question_zh' in q else 'question'
                    questions.append(q.get(lang_key, q.get('question', '')))

            # Create SecurityRisk object
            risk = SecurityRisk(
                id=risk_data['id'],
                name=risk_data.get('name', risk_data['id']),
                name_zh=risk_data.get('name_zh', risk_data.get('name', risk_data['id'])),
                severity=risk_data.get('severity', 'Medium'),
                description=risk_data.get('description', ''),
                description_zh=risk_data.get('description_zh', risk_data.get('description', '')),
                examples=risk_data.get('examples', []),
                impact=risk_data.get('impact', []),
                mitigation=risk_data.get('mitigation', []),
                assessment_questions=questions
            )

            risks.append(risk)

        return risks

    @staticmethod
    def create_template(output_file: Path):
        """Create a template custom risk file."""
        template = {
            'custom_risks': [
                {
                    'id': 'CUSTOM01',
                    'name': 'Custom Risk Name',
                    'name_zh': '自定义风险名称',
                    'category': 'custom',
                    'severity': 'High',
                    'enabled': True,
                    'description': 'Description of the risk',
                    'description_zh': '风险描述',
                    'examples': [
                        'Example 1',
                        '示例1'
                    ],
                    'impact': [
                        'Impact 1',
                        '影响1'
                    ],
                    'mitigation': [
                        'Mitigation step 1',
                        '修复步骤1'
                    ],
                    'assessment_questions': [
                        {
                            'question': 'Question 1?',
                            'question_zh': '问题1？',
                            'weight': 1.0,
                            'required': True
                        },
                        {
                            'question': 'Question 2?',
                            'question_zh': '问题2？',
                            'weight': 0.5,
                            'required': False
                        }
                    ],
                    'scoring': {
                        'positive_keywords': ['yes', 'implemented', '有', '已实施'],
                        'negative_keywords': ['no', 'missing', '没有', '缺少'],
                        'base_score': 50
                    }
                }
            ]
        }

        if output_file.suffix in ['.yaml', '.yml']:
            with open(output_file, 'w', encoding='utf-8') as f:
                yaml.dump(template, f, allow_unicode=True, default_flow_style=False)
        elif output_file.suffix == '.json':
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(template, f, ensure_ascii=False, indent=2)
