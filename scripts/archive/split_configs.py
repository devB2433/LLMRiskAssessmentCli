"""
生成独立的中英文配置文件
从双语配置文件中分离出单语言配置
"""

import json
from pathlib import Path


def split_owasp_config():
    """分离OWASP配置文件"""
    with open('knowledge/owasp_llm_top10_v2_complete.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 中文配置
    zh_data = {
        "version": "3.0",
        "language": "zh",
        "last_updated": "2026-03-04",
        "description": "OWASP LLM Top 10 安全风险评估（中文版）",
        "risks": []
    }

    # 英文配置
    en_data = {
        "version": "3.0",
        "language": "en",
        "last_updated": "2026-03-04",
        "description": "OWASP LLM Top 10 Security Risks Assessment (English)",
        "risks": []
    }

    for risk in data['risks']:
        # 中文风险
        zh_risk = {
            "id": risk['id'],
            "name": risk['name_zh'],
            "severity": risk['severity'],
            "description": risk['description_zh'],
            "examples": risk.get('examples', []),
            "impact": risk.get('impact', []),
            "mitigation": risk.get('mitigation', []),
            "assessment_questions": []
        }

        # 英文风险
        en_risk = {
            "id": risk['id'],
            "name": risk['name'],
            "severity": risk['severity'],
            "description": risk['description'],
            "examples": risk.get('examples', []),
            "impact": risk.get('impact', []),
            "mitigation": risk.get('mitigation', []),
            "assessment_questions": []
        }

        # 处理问题
        for q in risk['assessment_questions']:
            # 中文问题
            zh_question = {
                "question": q['question_zh'],
                "answer_options": []
            }

            # 英文问题
            en_question = {
                "question": q['question'],
                "answer_options": []
            }

            # 处理答案选项
            for opt in q['answer_options']:
                zh_opt = {
                    "value": opt['value'],
                    "label": opt.get('label_zh', opt.get('label', '')),
                    "description": opt.get('description_zh', opt.get('description', '')),
                    "score_impact": opt['score_impact']
                }
                en_opt = {
                    "value": opt['value'],
                    "label": opt.get('label', ''),
                    "description": opt.get('description', ''),
                    "score_impact": opt['score_impact']
                }

                zh_question['answer_options'].append(zh_opt)
                en_question['answer_options'].append(en_opt)

            zh_risk['assessment_questions'].append(zh_question)
            en_risk['assessment_questions'].append(en_question)

        zh_data['risks'].append(zh_risk)
        en_data['risks'].append(en_risk)

    # 保存中文配置
    Path('knowledge/zh').mkdir(parents=True, exist_ok=True)
    with open('knowledge/zh/owasp_llm_top10.json', 'w', encoding='utf-8') as f:
        json.dump(zh_data, f, ensure_ascii=False, indent=2)

    # 保存英文配置
    Path('knowledge/en').mkdir(parents=True, exist_ok=True)
    with open('knowledge/en/owasp_llm_top10.json', 'w', encoding='utf-8') as f:
        json.dump(en_data, f, ensure_ascii=False, indent=2)

    print("OWASP config split completed")
    print(f"  Chinese: knowledge/zh/owasp_llm_top10.json ({len(zh_data['risks'])} risks)")
    print(f"  English: knowledge/en/owasp_llm_top10.json ({len(en_data['risks'])} risks)")


def split_agent_config():
    """分离Agent配置文件"""
    with open('knowledge/ai_agent_risks_v2.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 中文配置
    zh_data = {
        "version": "3.0",
        "language": "zh",
        "last_updated": "2026-03-04",
        "description": "AI Agent 安全风险评估（中文版）",
        "agent_specific_risks": []
    }

    # 英文配置
    en_data = {
        "version": "3.0",
        "language": "en",
        "last_updated": "2026-03-04",
        "description": "AI Agent Security Risks Assessment (English)",
        "agent_specific_risks": []
    }

    for risk in data['agent_specific_risks']:
        # 中文风险
        zh_risk = {
            "id": risk['id'],
            "name": risk['name_zh'],
            "severity": risk['severity'],
            "description": risk['description_zh'],
            "examples": risk.get('examples', []),
            "impact": risk.get('impact', []),
            "mitigation": risk.get('mitigation', []),
            "assessment_questions": []
        }

        # 英文风险
        en_risk = {
            "id": risk['id'],
            "name": risk['name'],
            "severity": risk['severity'],
            "description": risk['description'],
            "examples": risk.get('examples', []),
            "impact": risk.get('impact', []),
            "mitigation": risk.get('mitigation', []),
            "assessment_questions": []
        }

        # 处理问题
        for q in risk['assessment_questions']:
            zh_question = {
                "question": q['question_zh'],
                "answer_options": []
            }
            en_question = {
                "question": q['question'],
                "answer_options": []
            }

            for opt in q['answer_options']:
                zh_opt = {
                    "value": opt['value'],
                    "label": opt.get('label_zh', opt.get('label', '')),
                    "description": opt.get('description_zh', opt.get('description', '')),
                    "score_impact": opt['score_impact']
                }
                en_opt = {
                    "value": opt['value'],
                    "label": opt.get('label', ''),
                    "description": opt.get('description', ''),
                    "score_impact": opt['score_impact']
                }

                zh_question['answer_options'].append(zh_opt)
                en_question['answer_options'].append(en_opt)

            zh_risk['assessment_questions'].append(zh_question)
            en_risk['assessment_questions'].append(en_question)

        zh_data['agent_specific_risks'].append(zh_risk)
        en_data['agent_specific_risks'].append(en_risk)

    with open('knowledge/zh/ai_agent_risks.json', 'w', encoding='utf-8') as f:
        json.dump(zh_data, f, ensure_ascii=False, indent=2)

    with open('knowledge/en/ai_agent_risks.json', 'w', encoding='utf-8') as f:
        json.dump(en_data, f, ensure_ascii=False, indent=2)

    print("Agent config split completed")
    print(f"  Chinese: knowledge/zh/ai_agent_risks.json ({len(zh_data['agent_specific_risks'])} risks)")
    print(f"  English: knowledge/en/ai_agent_risks.json ({len(en_data['agent_specific_risks'])} risks)")


def split_extended_config():
    """分离Extended配置文件"""
    with open('knowledge/extended_risks_v2.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    zh_data = {
        "version": "3.0",
        "language": "zh",
        "last_updated": "2026-03-04",
        "description": "扩展安全风险评估（中文版）",
        "extended_risks": []
    }

    en_data = {
        "version": "3.0",
        "language": "en",
        "last_updated": "2026-03-04",
        "description": "Extended Security Risks Assessment (English)",
        "extended_risks": []
    }

    for risk in data['extended_risks']:
        zh_risk = {
            "id": risk['id'],
            "name": risk['name_zh'],
            "category": risk.get('category', 'general'),
            "severity": risk['severity'],
            "enabled": risk.get('enabled', True),
            "description": risk['description_zh'],
            "assessment_questions": []
        }

        en_risk = {
            "id": risk['id'],
            "name": risk['name'],
            "category": risk.get('category', 'general'),
            "severity": risk['severity'],
            "enabled": risk.get('enabled', True),
            "description": risk['description'],
            "assessment_questions": []
        }

        for q in risk['assessment_questions']:
            zh_question = {
                "question": q['question_zh'],
                "answer_options": []
            }
            en_question = {
                "question": q['question'],
                "answer_options": []
            }

            for opt in q['answer_options']:
                zh_opt = {
                    "value": opt['value'],
                    "label": opt.get('label_zh', opt.get('label', '')),
                    "score_impact": opt['score_impact']
                }
                en_opt = {
                    "value": opt['value'],
                    "label": opt.get('label', ''),
                    "score_impact": opt['score_impact']
                }

                zh_question['answer_options'].append(zh_opt)
                en_question['answer_options'].append(en_opt)

            zh_risk['assessment_questions'].append(zh_question)
            en_risk['assessment_questions'].append(en_question)

        zh_data['extended_risks'].append(zh_risk)
        en_data['extended_risks'].append(en_risk)

    with open('knowledge/zh/extended_risks.json', 'w', encoding='utf-8') as f:
        json.dump(zh_data, f, ensure_ascii=False, indent=2)

    with open('knowledge/en/extended_risks.json', 'w', encoding='utf-8') as f:
        json.dump(en_data, f, ensure_ascii=False, indent=2)

    print("Extended config split completed")
    print(f"  Chinese: knowledge/zh/extended_risks.json ({len(zh_data['extended_risks'])} risks)")
    print(f"  English: knowledge/en/extended_risks.json ({len(en_data['extended_risks'])} risks)")


if __name__ == '__main__':
    print("Starting config file separation...")
    print("=" * 60)
    split_owasp_config()
    split_agent_config()
    split_extended_config()
    print("=" * 60)
    print("All config files separated successfully!")
