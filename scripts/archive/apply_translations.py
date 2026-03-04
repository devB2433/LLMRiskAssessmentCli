"""
应用所有翻译到配置文件
"""

import json
from pathlib import Path
from core.question_enhancer import QuestionEnhancer
from translations_owasp import OWASP_TRANSLATIONS
from translations_agent import AGENT_TRANSLATIONS
from translations_extended import EXTENDED_TRANSLATIONS

# 合并所有翻译
ALL_TRANSLATIONS = {}
ALL_TRANSLATIONS.update(OWASP_TRANSLATIONS)
ALL_TRANSLATIONS.update(AGENT_TRANSLATIONS)

# 添加Extended Risks翻译
for risk_id, risk_data in EXTENDED_TRANSLATIONS.items():
    for q_zh, q_en_data in risk_data['questions'].items():
        ALL_TRANSLATIONS[q_zh] = {
            'question': q_en_data['question'],
            'explanation': q_en_data['explanation'],
            'hints': []
        }

def apply_translations():
    """应用翻译到配置文件"""
    qe = QuestionEnhancer()

    # 更新中文配置
    print("Updating Chinese configs...")
    for config_file in ['knowledge/zh/owasp_llm_top10.json', 'knowledge/zh/ai_agent_risks.json', 'knowledge/zh/extended_risks.json']:
        if not Path(config_file).exists():
            continue

        with open(config_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        risks_key = 'risks' if 'risks' in data else ('agent_specific_risks' if 'agent_specific_risks' in data else 'extended_risks')
        count = 0

        for risk in data[risks_key]:
            for question in risk['assessment_questions']:
                q_text = question['question']
                # 从QuestionEnhancer获取中文数据
                for q_en, enh in qe.QUESTION_SPECIFIC_ENHANCEMENTS.items():
                    if q_en == q_text or enh.get('question_zh') == q_text:
                        question['explanation'] = enh.get('explanation_zh', '')
                        hints_zh = enh.get('hints_zh', [])
                        question['hints'] = hints_zh if isinstance(hints_zh, list) else [hints_zh] if hints_zh else []
                        count += 1
                        break

        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"  {Path(config_file).name}: {count} questions updated")

    # 更新英文配置
    print("\nUpdating English configs...")
    for config_file in ['knowledge/en/owasp_llm_top10.json', 'knowledge/en/ai_agent_risks.json', 'knowledge/en/extended_risks.json']:
        if not Path(config_file).exists():
            continue

        with open(config_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        risks_key = 'risks' if 'risks' in data else ('agent_specific_risks' if 'agent_specific_risks' in data else 'extended_risks')
        count = 0

        for risk in data[risks_key]:
            # 翻译Extended Risks的风险名称和描述
            if 'extended_risks' in config_file and risk['id'] in EXTENDED_TRANSLATIONS:
                risk['name'] = EXTENDED_TRANSLATIONS[risk['id']]['name']
                risk['description'] = EXTENDED_TRANSLATIONS[risk['id']]['description']

            for question in risk['assessment_questions']:
                q_text = question['question']
                if q_text in ALL_TRANSLATIONS:
                    # Extended translations have 'question' key, OWASP/Agent don't
                    if 'question' in ALL_TRANSLATIONS[q_text]:
                        question['question'] = ALL_TRANSLATIONS[q_text]['question']
                    question['explanation'] = ALL_TRANSLATIONS[q_text]['explanation']
                    question['hints'] = ALL_TRANSLATIONS[q_text]['hints']
                    count += 1

        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"  {Path(config_file).name}: {count} questions updated")

if __name__ == '__main__':
    apply_translations()
    print("\nDone!")
