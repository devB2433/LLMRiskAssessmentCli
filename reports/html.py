"""HTML report generator."""

from pathlib import Path
from datetime import datetime
from typing import Dict, Any


class HTMLReport:
    """Generate HTML format reports."""

    def __init__(self, language: str = 'zh'):
        self.language = language

    def generate(self, results: Dict[str, Any], output_dir: Path) -> Path:
        """Generate HTML report."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"security_assessment_{timestamp}.html"
        output_path = output_dir / filename

        content = self._build_html(results)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return output_path

    def _build_html(self, results: Dict[str, Any]) -> str:
        """Build HTML content."""
        summary = results['summary']
        assessments = results['assessments']

        title = "AI Agent 安全评估报告" if self.language == 'zh' else "AI Agent Security Assessment Report"

        html = f"""<!DOCTYPE html>
<html lang="{'zh-CN' if self.language == 'zh' else 'en'}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
            padding: 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 30px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            margin-bottom: 15px;
        }}
        h3 {{
            color: #555;
            margin-top: 20px;
            margin-bottom: 10px;
        }}
        .summary-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }}
        .summary-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        .summary-card h3 {{
            color: white;
            font-size: 14px;
            margin-bottom: 10px;
        }}
        .summary-card .value {{
            font-size: 32px;
            font-weight: bold;
        }}
        .severity-badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 4px;
            font-size: 12px;
            font-weight: bold;
            margin-right: 8px;
        }}
        .severity-critical {{ background: #e74c3c; color: white; }}
        .severity-high {{ background: #e67e22; color: white; }}
        .severity-medium {{ background: #f39c12; color: white; }}
        .severity-low {{ background: #27ae60; color: white; }}
        .risk-card {{
            background: #f8f9fa;
            border-left: 4px solid #3498db;
            padding: 20px;
            margin: 20px 0;
            border-radius: 4px;
        }}
        .risk-card.critical {{ border-left-color: #e74c3c; }}
        .risk-card.high {{ border-left-color: #e67e22; }}
        .risk-card.medium {{ border-left-color: #f39c12; }}
        .risk-card.low {{ border-left-color: #27ae60; }}
        .score {{
            font-size: 24px;
            font-weight: bold;
            color: #3498db;
        }}
        .qa-section {{
            background: white;
            padding: 15px;
            margin: 10px 0;
            border-radius: 4px;
            border: 1px solid #e0e0e0;
        }}
        .question {{
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 8px;
        }}
        .answer {{
            color: #555;
            padding-left: 20px;
        }}
        .analysis {{
            background: #e8f4f8;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
            border-left: 3px solid #3498db;
        }}
        .footer {{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #e0e0e0;
            color: #777;
            font-size: 14px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #e0e0e0;
        }}
        th {{
            background: #f8f9fa;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🛡️ {title}</h1>
        <p><strong>{'生成时间' if self.language == 'zh' else 'Generated'}:</strong> {results['timestamp']}</p>
        <p><strong>{'评估模式' if self.language == 'zh' else 'Assessment Mode'}:</strong> {results['mode']}</p>

        <h2>{'执行摘要' if self.language == 'zh' else 'Executive Summary'}</h2>
        <div class="summary-grid">
            <div class="summary-card">
                <h3>{'评估风险数' if self.language == 'zh' else 'Risks Assessed'}</h3>
                <div class="value">{summary['total_risks_assessed']}</div>
            </div>
            <div class="summary-card">
                <h3>{'平均安全分数' if self.language == 'zh' else 'Avg Security Score'}</h3>
                <div class="value">{summary['average_security_score']}/100</div>
            </div>
            <div class="summary-card">
                <h3>{'整体态势' if self.language == 'zh' else 'Overall Posture'}</h3>
                <div class="value" style="font-size: 24px;">{summary['overall_posture']}</div>
            </div>
        </div>

        <h3>{'风险分布' if self.language == 'zh' else 'Risk Distribution'}</h3>
        <table>
            <tr>
                <th>{'严重程度' if self.language == 'zh' else 'Severity'}</th>
                <th>{'数量' if self.language == 'zh' else 'Count'}</th>
            </tr>
            <tr>
                <td><span class="severity-badge severity-critical">{'严重' if self.language == 'zh' else 'Critical'}</span></td>
                <td>{summary['severity_distribution']['Critical']}</td>
            </tr>
            <tr>
                <td><span class="severity-badge severity-high">{'高' if self.language == 'zh' else 'High'}</span></td>
                <td>{summary['severity_distribution']['High']}</td>
            </tr>
            <tr>
                <td><span class="severity-badge severity-medium">{'中' if self.language == 'zh' else 'Medium'}</span></td>
                <td>{summary['severity_distribution']['Medium']}</td>
            </tr>
            <tr>
                <td><span class="severity-badge severity-low">{'低' if self.language == 'zh' else 'Low'}</span></td>
                <td>{summary['severity_distribution']['Low']}</td>
            </tr>
        </table>

        <h2>{'详细评估结果' if self.language == 'zh' else 'Detailed Assessment Results'}</h2>
"""

        # Sort by severity
        severity_order = {'Critical': 0, 'High': 1, 'Medium': 2, 'Low': 3}
        sorted_assessments = sorted(
            assessments.items(),
            key=lambda x: severity_order.get(x[1]['severity_level'], 4)
        )

        for risk_id, assessment in sorted_assessments:
            severity_class = assessment['severity_level'].lower()
            severity_label = {
                'Critical': '严重' if self.language == 'zh' else 'Critical',
                'High': '高' if self.language == 'zh' else 'High',
                'Medium': '中' if self.language == 'zh' else 'Medium',
                'Low': '低' if self.language == 'zh' else 'Low'
            }.get(assessment['severity_level'], assessment['severity_level'])

            html += f"""
        <div class="risk-card {severity_class}">
            <h3>{assessment['risk_name']}</h3>
            <p>
                <span class="severity-badge severity-{severity_class}">{severity_label}</span>
                <span class="score">{assessment['score']}/100</span>
            </p>
            <p><strong>{'风险ID' if self.language == 'zh' else 'Risk ID'}:</strong> {assessment['risk_id']}</p>

            <h4>{'评估问答' if self.language == 'zh' else 'Assessment Q&A'}</h4>
"""

            for qa in assessment['answers']:
                html += f"""
            <div class="qa-section">
                <div class="question">Q: {qa['question']}</div>
                <div class="answer">A: {qa['answer']}</div>
            </div>
"""

            if assessment.get('llm_analysis'):
                html += f"""
            <div class="analysis">
                <h4>{'AI 分析' if self.language == 'zh' else 'AI Analysis'}</h4>
                <p>{assessment['llm_analysis'].replace(chr(10), '<br>')}</p>
            </div>
"""

            html += """
        </div>
"""

        html += f"""
        <div class="footer">
            <p>{'本报告由 LLM Security Consultant 自动生成' if self.language == 'zh' else 'This report was automatically generated by LLM Security Consultant'}</p>
            <p>{'基于 OWASP LLM Top 10 和 AI Agent Top 10 安全风险框架' if self.language == 'zh' else 'Based on OWASP LLM Top 10 and AI Agent Top 10 Security Risks'}</p>
        </div>
    </div>
</body>
</html>
"""

        return html
