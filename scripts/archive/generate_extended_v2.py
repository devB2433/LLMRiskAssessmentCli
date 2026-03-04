"""
生成Extended risks的v2格式配置文件
"""

import yaml
import json

# Extended risks问题翻译（中文->英文）
EXTENDED_TRANSLATIONS = {
    # MODEL01-03
    "训练数据来源是否可信？": "Are training data sources trustworthy?",
    "是否有数据验证和清洗流程？": "Is there a data validation and cleaning process?",
    "是否监控模型行为异常？": "Do you monitor for abnormal model behavior?",
    "是否有模型版本控制和回滚机制？": "Is there model version control and rollback mechanism?",
    "是否测试过对抗样本攻击？": "Have you tested against adversarial examples?",
    "是否有输入验证和异常检测？": "Is there input validation and anomaly detection?",
    "是否使用对抗训练增强鲁棒性？": "Do you use adversarial training for robustness?",
    "模型输出是否包含过多信息？": "Do model outputs contain excessive information?",
    "是否使用差分隐私技术？": "Do you use differential privacy techniques?",
    "是否限制模型查询频率？": "Are model query rates limited?",

    # OPS01-03
    "部署环境是否隔离？": "Is the deployment environment isolated?",
    "是否使用容器安全扫描？": "Do you use container security scanning?",
    "是否有网络访问控制？": "Is there network access control?",
    "是否定期更新依赖和补丁？": "Are dependencies and patches regularly updated?",
    "是否监控模型性能指标？": "Do you monitor model performance metrics?",
    "是否有异常行为告警？": "Are there alerts for abnormal behavior?",
    "是否记录所有API调用？": "Are all API calls logged?",
    "是否有实时监控仪表板？": "Is there a real-time monitoring dashboard?",
    "是否监控模型性能变化？": "Do you monitor model performance changes?",
    "是否有模型重训练机制？": "Is there a model retraining mechanism?",
    "是否跟踪数据分布变化？": "Do you track data distribution changes?",

    # PRIVACY01-02, COMPLIANCE01
    "是否符合GDPR/CCPA要求？": "Do you comply with GDPR/CCPA requirements?",
    "是否获得用户数据使用同意？": "Do you obtain user consent for data usage?",
    "是否实施数据最小化原则？": "Do you implement data minimization principles?",
    "是否有数据删除机制？": "Is there a data deletion mechanism?",
    "是否涉及跨境数据传输？": "Does it involve cross-border data transfer?",
    "是否符合数据本地化要求？": "Do you comply with data localization requirements?",
    "是否有数据传输协议？": "Are there data transfer agreements?",
    "是否了解适用的AI法规？": "Are you aware of applicable AI regulations?",
    "是否有合规检查流程？": "Is there a compliance checking process?",
    "是否记录AI决策过程？": "Are AI decision processes recorded?",
    "是否有人工审核机制？": "Is there a human review mechanism?",

    # BCP01-02
    "是否有灾难恢复计划？": "Is there a disaster recovery plan?",
    "是否有备份模型？": "Are there backup models?",
    "是否测试过故障切换？": "Have you tested failover?",
    "RTO和RPO是否明确？": "Are RTO and RPO clearly defined?",
    "是否依赖单一供应商？": "Do you depend on a single vendor?",
    "是否有迁移计划？": "Is there a migration plan?",
    "数据是否可导出？": "Is data exportable?",

    # ETHICS01-03
    "是否测试过模型偏见？": "Have you tested for model bias?",
    "训练数据是否代表性充分？": "Is training data sufficiently representative?",
    "是否有公平性指标？": "Are there fairness metrics?",
    "是否有偏见缓解措施？": "Are there bias mitigation measures?",
    "AI决策是否可解释？": "Are AI decisions explainable?",
    "是否提供决策依据？": "Are decision rationales provided?",
    "用户是否知道在与AI交互？": "Do users know they're interacting with AI?",
    "是否明确AI系统责任人？": "Is AI system accountability clearly defined?",
    "是否有事故响应流程？": "Is there an incident response process?",
    "是否有保险覆盖？": "Is there insurance coverage?",

    # SUPPLY01-02
    "是否验证第三方模型来源？": "Do you verify third-party model sources?",
    "是否测试模型安全性？": "Do you test model security?",
    "是否有模型审计？": "Is there model auditing?",
    "是否有API备份方案？": "Is there an API backup plan?",
    "是否监控API可用性？": "Do you monitor API availability?",
    "是否有SLA保障？": "Are there SLA guarantees?",
}

# 答案模板
ANSWER_TEMPLATES = {
    "yes_no": [
        {"value": "yes", "label": "Yes", "label_zh": "是", "score_impact": 1.0},
        {"value": "no", "label": "No", "label_zh": "否", "score_impact": -1.0},
        {"value": "unknown", "label": "Unknown", "label_zh": "不确定", "score_impact": -0.5},
        {"value": "custom", "label": "Custom input...", "label_zh": "自定义输入...", "score_impact": 0.0}
    ],
    "testing": [
        {"value": "comprehensive", "label": "Yes, comprehensive testing", "label_zh": "是，全面测试", "score_impact": 1.0},
        {"value": "basic", "label": "Yes, basic testing", "label_zh": "是，基础测试", "score_impact": 0.5},
        {"value": "no", "label": "No testing", "label_zh": "无测试", "score_impact": -1.0},
        {"value": "unknown", "label": "Unknown", "label_zh": "不确定", "score_impact": -0.5},
        {"value": "custom", "label": "Custom input...", "label_zh": "自定义输入...", "score_impact": 0.0}
    ],
    "monitoring": [
        {"value": "realtime", "label": "Yes, real-time", "label_zh": "是，实时", "score_impact": 1.0},
        {"value": "periodic", "label": "Yes, periodic", "label_zh": "是，定期", "score_impact": 0.4},
        {"value": "no", "label": "No monitoring", "label_zh": "无监控", "score_impact": -1.0},
        {"value": "unknown", "label": "Unknown", "label_zh": "不确定", "score_impact": -0.5},
        {"value": "custom", "label": "Custom input...", "label_zh": "自定义输入...", "score_impact": 0.0}
    ]
}

# 问题类型映射（简化版，大部分用yes_no）
def get_answer_type(question_zh):
    if "测试" in question_zh:
        return "testing"
    elif "监控" in question_zh:
        return "monitoring"
    else:
        return "yes_no"

def convert_extended_risks():
    with open('knowledge/extended_risks.yaml', 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)

    new_data = {
        "version": "2.0",
        "last_updated": "2026-03-04",
        "description": "Extended AI Security Risks with enhanced question format",
        "extended_risks": []
    }

    for risk in data['extended_risks']:
        new_risk = {
            "id": risk['id'],
            "name": risk['name'],
            "name_zh": risk['name_zh'],
            "category": risk.get('category', 'general'),
            "severity": risk['severity'],
            "enabled": risk.get('enabled', True),
            "description": risk['description'],
            "description_zh": risk['description_zh'],
            "assessment_questions": []
        }

        for question_zh in risk['assessment_questions']:
            question_en = EXTENDED_TRANSLATIONS.get(question_zh, question_zh)
            answer_type = get_answer_type(question_zh)
            answer_options = ANSWER_TEMPLATES[answer_type]

            new_question = {
                "question": question_en,
                "question_zh": question_zh,
                "answer_options": answer_options
            }
            new_risk['assessment_questions'].append(new_question)

        new_data['extended_risks'].append(new_risk)

    with open('knowledge/extended_risks_v2.json', 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)

    print("Extended Risks v2 配置文件已生成")
    print(f"包含 {len(new_data['extended_risks'])} 个风险")
    total = sum(len(r['assessment_questions']) for r in new_data['extended_risks'])
    print(f"包含 {total} 个问题")

if __name__ == "__main__":
    convert_extended_risks()
