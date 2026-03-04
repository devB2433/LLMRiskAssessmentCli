"""ZHIPU AI (智谱AI) client for intelligent security analysis."""

import os
from typing import Dict, List, Any, Optional
from zhipuai import ZhipuAI


class LLMClient:
    """Client for interacting with ZHIPU AI API."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('ZHIPUAI_API_KEY')
        if not self.api_key:
            raise ValueError(
                "ZHIPUAI_API_KEY not found. "
                "Set it as environment variable or pass to constructor."
            )
        self.client = ZhipuAI(api_key=self.api_key)
        self.model = "glm-4-plus"  # 使用GLM-4-Plus模型

    def analyze_risk(
        self,
        risk_context: Dict[str, Any],
        user_answers: Dict[str, str],
        language: str = 'zh'
    ) -> str:
        """Analyze security risk based on user answers."""
        prompt = self._build_risk_analysis_prompt(
            risk_context, user_answers, language
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
            temperature=0.7
        )

        return response.choices[0].message.content

    def generate_recommendations(
        self,
        assessment_results: Dict[str, Any],
        language: str = 'zh'
    ) -> str:
        """Generate personalized security recommendations."""
        prompt = self._build_recommendations_prompt(
            assessment_results, language
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=3000,
            temperature=0.7
        )

        return response.choices[0].message.content

    def explain_vulnerability(
        self,
        vulnerability: Dict[str, Any],
        context: str,
        language: str = 'zh'
    ) -> str:
        """Explain a specific vulnerability in context."""
        prompt = self._build_explanation_prompt(
            vulnerability, context, language
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1500,
            temperature=0.7
        )

        return response.choices[0].message.content

    def _build_risk_analysis_prompt(
        self,
        risk_context: Dict[str, Any],
        user_answers: Dict[str, str],
        language: str
    ) -> str:
        """Build prompt for risk analysis."""
        if language == 'zh':
            prompt = f"""你是一位AI安全专家。请分析以下安全风险评估结果：

风险信息：
- ID: {risk_context['id']}
- 名称: {risk_context['name_zh']}
- 严重程度: {risk_context['severity']}
- 描述: {risk_context['description_zh']}

用户回答：
"""
            for q, a in user_answers.items():
                prompt += f"Q: {q}\nA: {a}\n\n"

            prompt += """
请提供：
1. 风险评估（当前安全状况）
2. 具体问题点
3. 优先级建议
4. 快速修复建议

请用简洁、专业的中文回答。"""
        else:
            prompt = f"""You are an AI security expert. Analyze this security risk assessment:

Risk Information:
- ID: {risk_context['id']}
- Name: {risk_context['name']}
- Severity: {risk_context['severity']}
- Description: {risk_context['description']}

User Answers:
"""
            for q, a in user_answers.items():
                prompt += f"Q: {q}\nA: {a}\n\n"

            prompt += """
Provide:
1. Risk assessment (current security posture)
2. Specific issues identified
3. Priority recommendations
4. Quick fix suggestions

Be concise and professional."""

        return prompt

    def _build_recommendations_prompt(
        self,
        assessment_results: Dict[str, Any],
        language: str
    ) -> str:
        """Build prompt for generating recommendations."""
        if language == 'zh':
            return f"""基于以下AI Agent安全评估结果，生成详细的安全改进建议：

评估结果：
{assessment_results}

请提供：
1. 执行摘要（3-5句话）
2. 关键发现（按严重程度排序）
3. 详细修复建议（包括实施步骤）
4. 优先级路线图
5. 监控建议

使用专业但易懂的中文。"""
        else:
            return f"""Based on this AI Agent security assessment, generate detailed recommendations:

Assessment Results:
{assessment_results}

Provide:
1. Executive summary (3-5 sentences)
2. Key findings (sorted by severity)
3. Detailed remediation steps
4. Priority roadmap
5. Monitoring recommendations

Be professional yet accessible."""

    def _build_explanation_prompt(
        self,
        vulnerability: Dict[str, Any],
        context: str,
        language: str
    ) -> str:
        """Build prompt for vulnerability explanation."""
        if language == 'zh':
            return f"""解释以下安全漏洞及其在特定场景下的影响：

漏洞信息：
{vulnerability}

应用场景：
{context}

请提供：
1. 漏洞原理（简单易懂）
2. 实际攻击场景示例
3. 潜在影响
4. 具体修复方法

用中文，避免过于技术化的术语。"""
        else:
            return f"""Explain this security vulnerability and its impact in context:

Vulnerability:
{vulnerability}

Context:
{context}

Provide:
1. How it works (in simple terms)
2. Real-world attack scenarios
3. Potential impact
4. Specific remediation steps

Be clear and avoid overly technical jargon."""
