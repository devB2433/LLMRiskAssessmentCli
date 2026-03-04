"""Markdown report generator."""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any


class MarkdownReport:
    """Generate Markdown format reports."""

    def __init__(self, language: str = 'zh'):
        self.language = language

    def generate(self, results: Dict[str, Any], output_dir: Path) -> Path:
        """Generate Markdown report."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"security_assessment_{timestamp}.md"
        output_path = output_dir / filename

        content = self._build_content(results)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return output_path

    def _build_content(self, results: Dict[str, Any]) -> str:
        """Build Markdown content."""
        if self.language == 'zh':
            return self._build_zh_content(results)
        else:
            return self._build_en_content(results)

    def _build_zh_content(self, results: Dict[str, Any]) -> str:
        """Build Chinese Markdown content."""
        summary = results['summary']
        assessments = results['assessments']

        content = f"""# AI Agent 安全评估报告

**生成时间:** {results['timestamp']}
**评估模式:** {results['mode']}

---

## 执行摘要

- **评估风险数:** {summary['total_risks_assessed']}
- **平均安全分数:** {summary['average_security_score']}/100
- **整体安全态势:** {summary['overall_posture']}

### 风险分布

| 严重程度 | 数量 |
|---------|------|
| 🔴 严重 (Critical) | {summary['severity_distribution']['Critical']} |
| 🟠 高 (High) | {summary['severity_distribution']['High']} |
| 🟡 中 (Medium) | {summary['severity_distribution']['Medium']} |
| 🟢 低 (Low) | {summary['severity_distribution']['Low']} |

---

## 详细评估结果

"""

        # Sort by severity
        severity_order = {'Critical': 0, 'High': 1, 'Medium': 2, 'Low': 3}
        sorted_assessments = sorted(
            assessments.items(),
            key=lambda x: severity_order.get(x[1]['severity_level'], 4)
        )

        for risk_id, assessment in sorted_assessments:
            severity_emoji = {
                'Critical': '🔴',
                'High': '🟠',
                'Medium': '🟡',
                'Low': '🟢'
            }.get(assessment['severity_level'], '⚪')

            content += f"""### {severity_emoji} {assessment['risk_name']}

**风险ID:** {assessment['risk_id']}
**原始严重程度:** {assessment['severity']}
**评估后严重程度:** {assessment['severity_level']}
**安全分数:** {assessment['score']}/100

#### 评估问答

"""
            for qa in assessment['answers']:
                content += f"""**Q:** {qa['question']}
**A:** {qa['answer']}

"""

            if assessment.get('llm_analysis'):
                content += f"""#### AI 分析

{assessment['llm_analysis']}

"""

            content += "---\n\n"

        content += f"""## 建议措施

### 优先级 1: 立即处理

处理所有标记为"严重"的风险项。

### 优先级 2: 短期内处理

在1-2周内处理所有"高"风险项。

### 优先级 3: 中期规划

在1个月内处理"中"风险项。

### 优先级 4: 持续改进

将"低"风险项纳入常规安全改进计划。

---

## 附录

### 关于本报告

本报告由 LLM Security Consultant 自动生成，基于：
- OWASP LLM Top 10
- AI Agent Top 10 安全风险
- 2周安全审计框架

### 免责声明

本报告仅供参考，不构成法律或专业安全建议。建议咨询专业安全团队进行深入评估。
"""

        return content

    def _build_en_content(self, results: Dict[str, Any]) -> str:
        """Build English Markdown content."""
        summary = results['summary']
        assessments = results['assessments']

        content = f"""# AI Agent Security Assessment Report

**Generated:** {results['timestamp']}
**Assessment Mode:** {results['mode']}

---

## Executive Summary

- **Risks Assessed:** {summary['total_risks_assessed']}
- **Average Security Score:** {summary['average_security_score']}/100
- **Overall Security Posture:** {summary['overall_posture']}

### Risk Distribution

| Severity | Count |
|----------|-------|
| 🔴 Critical | {summary['severity_distribution']['Critical']} |
| 🟠 High | {summary['severity_distribution']['High']} |
| 🟡 Medium | {summary['severity_distribution']['Medium']} |
| 🟢 Low | {summary['severity_distribution']['Low']} |

---

## Detailed Assessment Results

"""

        severity_order = {'Critical': 0, 'High': 1, 'Medium': 2, 'Low': 3}
        sorted_assessments = sorted(
            assessments.items(),
            key=lambda x: severity_order.get(x[1]['severity_level'], 4)
        )

        for risk_id, assessment in sorted_assessments:
            severity_emoji = {
                'Critical': '🔴',
                'High': '🟠',
                'Medium': '🟡',
                'Low': '🟢'
            }.get(assessment['severity_level'], '⚪')

            content += f"""### {severity_emoji} {assessment['risk_name']}

**Risk ID:** {assessment['risk_id']}
**Base Severity:** {assessment['severity']}
**Assessed Severity:** {assessment['severity_level']}
**Security Score:** {assessment['score']}/100

#### Assessment Q&A

"""
            for qa in assessment['answers']:
                content += f"""**Q:** {qa['question']}
**A:** {qa['answer']}

"""

            if assessment.get('llm_analysis'):
                content += f"""#### AI Analysis

{assessment['llm_analysis']}

"""

            content += "---\n\n"

        content += f"""## Recommendations

### Priority 1: Immediate Action

Address all "Critical" severity findings immediately.

### Priority 2: Short-term

Address all "High" severity findings within 1-2 weeks.

### Priority 3: Medium-term

Address "Medium" severity findings within 1 month.

### Priority 4: Continuous Improvement

Include "Low" severity findings in regular security improvement plans.

---

## Appendix

### About This Report

This report was automatically generated by LLM Security Consultant, based on:
- OWASP LLM Top 10
- AI Agent Top 10 Security Risks
- 2-Week Security Audit Framework

### Disclaimer

This report is for reference only and does not constitute legal or professional security advice.
Consult professional security teams for in-depth assessment.
"""

        return content
