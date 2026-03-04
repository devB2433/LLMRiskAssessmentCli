"""
生成AI Agent risks的v2格式配置文件
"""

import json

# AI Agent问题翻译
AGENT_TRANSLATIONS = {
    # AGENT01 - Tool/API Misuse
    "Do you validate all tool/API parameters before execution?": "是否在执行前验证所有工具/API参数？",
    "Are destructive operations protected by approval workflows?": "破坏性操作是否受审批流程保护？",
    "Is there monitoring for unusual tool usage patterns?": "是否监控异常的工具使用模式？",
    "Do you log all tool/API calls with context?": "是否记录所有工具/API调用及其上下文？",

    # AGENT02 - Permission Escalation
    "Are agent permissions based on least privilege?": "Agent权限是否基于最小权限原则？",
    "Do you validate permission chains across tool calls?": "是否验证工具调用链的权限？",
    "Is there monitoring for permission escalation attempts?": "是否监控权限提升尝试？",
    "Are agent roles and permissions regularly audited?": "是否定期审计Agent角色和权限？",

    # AGENT03 - Multi-Step Attack Chains
    "Do you monitor for suspicious action sequences?": "是否监控可疑的操作序列？",
    "Is there behavioral analysis across sessions?": "是否跨会话进行行为分析？",
    "Can you detect gradual privilege accumulation?": "是否能检测权限的逐步累积？",
    "Are there circuit breakers for anomalous behavior?": "是否有异常行为的熔断机制？",

    # AGENT04 - Autonomous Decision Risks
    "Are critical decisions subject to human approval?": "关键决策是否需要人工审批？",
    "Do you use confidence thresholds for autonomous actions?": "是否对自主操作使用置信度阈值？",
    "Is there a dry-run mode for testing decisions?": "是否有用于测试决策的模拟运行模式？",
    "Are all autonomous decisions logged and auditable?": "是否记录所有自主决策并可审计？",

    # AGENT05 - Context Poisoning
    "Do you validate the integrity of agent context?": "是否验证Agent上下文的完整性？",
    "Is there protection against context manipulation?": "是否有防止上下文操纵的保护措施？",
    "Can you detect anomalous context changes?": "是否能检测异常的上下文变化？",
    "Are there mechanisms to reset compromised context?": "是否有重置被污染上下文的机制？",

    # AGENT06 - Data Exfiltration via Tools
    "Do you monitor data flows through agent tools?": "是否监控通过Agent工具的数据流？",
    "Is there DLP for agent-generated outputs?": "是否对Agent生成的输出实施DLP？",
    "Are sensitive data access patterns monitored?": "是否监控敏感数据访问模式？",
    "Do you classify and tag sensitive data?": "是否对敏感数据进行分类和标记？",

    # AGENT07 - Goal Misalignment
    "Are agent goals clearly defined and measurable?": "Agent目标是否清晰定义且可衡量？",
    "Do you monitor for goal drift or misalignment?": "是否监控目标漂移或错位？",
    "Are there guardrails to prevent harmful shortcuts?": "是否有防止有害捷径的护栏？",
    "Is there regular review of agent objectives?": "是否定期审查Agent目标？",

    # AGENT08 - Interaction Manipulation
    "Is the agent clearly identified as non-human?": "Agent是否明确标识为非人类？",
    "Are there limits on persuasive interactions?": "是否限制说服性交互？",
    "Do you monitor for manipulation attempts?": "是否监控操纵尝试？",
    "Are users educated about agent capabilities?": "是否教育用户了解Agent能力？",

    # AGENT09 - Resource Exhaustion
    "Are there resource limits for agent operations?": "是否对Agent操作设置资源限制？",
    "Do you monitor and alert on resource usage?": "是否监控资源使用并告警？",
    "Are there circuit breakers for runaway agents?": "是否有失控Agent的熔断机制？",
    "Is there cost tracking and budgeting?": "是否有成本跟踪和预算？",

    # AGENT10 - Inadequate Monitoring
    "Do you log all agent actions and decisions?": "是否记录所有Agent操作和决策？",
    "Is there real-time monitoring of agent behavior?": "是否实时监控Agent行为？",
    "Can you explain agent decision-making?": "是否能解释Agent的决策过程？",
    "Are audit trails maintained and reviewable?": "是否维护可审查的审计日志？",
}

# 答案模板（复用OWASP的）
ANSWER_TEMPLATES = {
    "validation": [
        {"value": "comprehensive", "label": "Yes, comprehensive validation", "label_zh": "是，全面验证", "score_impact": 1.0},
        {"value": "basic", "label": "Yes, basic validation", "label_zh": "是，基础验证", "score_impact": 0.5},
        {"value": "partial", "label": "Partial validation", "label_zh": "部分验证", "score_impact": 0.2},
        {"value": "no", "label": "No validation", "label_zh": "无验证", "score_impact": -1.0},
        {"value": "unknown", "label": "Unknown", "label_zh": "不确定", "score_impact": -0.5},
        {"value": "custom", "label": "Custom input...", "label_zh": "自定义输入...", "score_impact": 0.0}
    ],
    "monitoring": [
        {"value": "realtime", "label": "Yes, real-time automated", "label_zh": "是，实时自动", "score_impact": 1.0},
        {"value": "periodic", "label": "Yes, periodic review", "label_zh": "是，定期审查", "score_impact": 0.4},
        {"value": "no", "label": "No monitoring", "label_zh": "无监控", "score_impact": -1.0},
        {"value": "unknown", "label": "Unknown", "label_zh": "不确定", "score_impact": -0.5},
        {"value": "custom", "label": "Custom input...", "label_zh": "自定义输入...", "score_impact": 0.0}
    ],
    "yes_no": [
        {"value": "yes", "label": "Yes", "label_zh": "是", "score_impact": 1.0},
        {"value": "no", "label": "No", "label_zh": "否", "score_impact": -1.0},
        {"value": "unknown", "label": "Unknown", "label_zh": "不确定", "score_impact": -0.5},
        {"value": "custom", "label": "Custom input...", "label_zh": "自定义输入...", "score_impact": 0.0}
    ]
}

# 问题答案类型映射
QUESTION_TYPES = {
    "Do you validate all tool/API parameters before execution?": "validation",
    "Are destructive operations protected by approval workflows?": "yes_no",
    "Is there monitoring for unusual tool usage patterns?": "monitoring",
    "Do you log all tool/API calls with context?": "yes_no",

    "Are agent permissions based on least privilege?": "yes_no",
    "Do you validate permission chains across tool calls?": "validation",
    "Is there monitoring for permission escalation attempts?": "monitoring",
    "Are agent roles and permissions regularly audited?": "yes_no",

    "Do you monitor for suspicious action sequences?": "monitoring",
    "Is there behavioral analysis across sessions?": "yes_no",
    "Can you detect gradual privilege accumulation?": "yes_no",
    "Are there circuit breakers for anomalous behavior?": "yes_no",

    "Are critical decisions subject to human approval?": "yes_no",
    "Do you use confidence thresholds for autonomous actions?": "yes_no",
    "Is there a dry-run mode for testing decisions?": "yes_no",
    "Are all autonomous decisions logged and auditable?": "yes_no",

    "Do you validate the integrity of agent context?": "validation",
    "Is there protection against context manipulation?": "yes_no",
    "Can you detect anomalous context changes?": "yes_no",
    "Are there mechanisms to reset compromised context?": "yes_no",

    "Do you monitor data flows through agent tools?": "monitoring",
    "Is there DLP for agent-generated outputs?": "yes_no",
    "Are sensitive data access patterns monitored?": "monitoring",
    "Do you classify and tag sensitive data?": "yes_no",

    "Are agent goals clearly defined and measurable?": "yes_no",
    "Do you monitor for goal drift or misalignment?": "monitoring",
    "Are there guardrails to prevent harmful shortcuts?": "yes_no",
    "Is there regular review of agent objectives?": "yes_no",

    "Is the agent clearly identified as non-human?": "yes_no",
    "Are there limits on persuasive interactions?": "yes_no",
    "Do you monitor for manipulation attempts?": "monitoring",
    "Are users educated about agent capabilities?": "yes_no",

    "Are there resource limits for agent operations?": "yes_no",
    "Do you monitor and alert on resource usage?": "monitoring",
    "Are there circuit breakers for runaway agents?": "yes_no",
    "Is there cost tracking and budgeting?": "yes_no",

    "Do you log all agent actions and decisions?": "yes_no",
    "Is there real-time monitoring of agent behavior?": "monitoring",
    "Can you explain agent decision-making?": "yes_no",
    "Are audit trails maintained and reviewable?": "yes_no",
}

def convert_agent_risks():
    with open('knowledge/ai_agent_risks.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    new_data = {
        "version": "2.0",
        "last_updated": "2026-03-04",
        "description": "AI Agent Security Risks with enhanced question format",
        "agent_specific_risks": []
    }

    for risk in data['agent_specific_risks']:
        new_risk = {
            "id": risk['id'],
            "name": risk['name'],
            "name_zh": risk['name_zh'],
            "severity": risk['severity'],
            "description": risk['description'],
            "description_zh": risk['description_zh'],
            "examples": risk['examples'],
            "impact": risk['impact'],
            "mitigation": risk['mitigation'],
            "assessment_questions": []
        }

        for question in risk['assessment_questions']:
            question_zh = AGENT_TRANSLATIONS.get(question, question)
            answer_type = QUESTION_TYPES.get(question, "yes_no")
            answer_options = ANSWER_TEMPLATES[answer_type]

            new_question = {
                "question": question,
                "question_zh": question_zh,
                "answer_options": answer_options
            }
            new_risk['assessment_questions'].append(new_question)

        new_data['agent_specific_risks'].append(new_risk)

    with open('knowledge/ai_agent_risks_v2.json', 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)

    print("AI Agent Risks v2 配置文件已生成")
    print(f"包含 {len(new_data['agent_specific_risks'])} 个风险")
    total = sum(len(r['assessment_questions']) for r in new_data['agent_specific_risks'])
    print(f"包含 {total} 个问题")

if __name__ == "__main__":
    convert_agent_risks()
