"""
专门用于应用Extended Risks翻译的脚本
通过匹配中文问题来更新英文配置
"""

import json
from pathlib import Path
from translations_extended import EXTENDED_TRANSLATIONS

def apply_extended_translations():
    """应用Extended Risks翻译"""

    # 读取中文配置
    with open('knowledge/zh/extended_risks.json', 'r', encoding='utf-8') as f:
        zh_data = json.load(f)

    # 读取英文配置
    with open('knowledge/en/extended_risks.json', 'r', encoding='utf-8') as f:
        en_data = json.load(f)

    count = 0

    # 遍历每个风险
    for zh_risk, en_risk in zip(zh_data['extended_risks'], en_data['extended_risks']):
        risk_id = zh_risk['id']

        # 更新风险名称和描述
        if risk_id in EXTENDED_TRANSLATIONS:
            en_risk['name'] = EXTENDED_TRANSLATIONS[risk_id]['name']
            en_risk['description'] = EXTENDED_TRANSLATIONS[risk_id]['description']
            print(f"Updated {risk_id}: {en_risk['name']}")

        # 遍历每个问题
        for zh_q, en_q in zip(zh_risk['assessment_questions'], en_risk['assessment_questions']):
            zh_question_text = zh_q['question']

            # 在翻译字典中查找
            if risk_id in EXTENDED_TRANSLATIONS:
                questions_dict = EXTENDED_TRANSLATIONS[risk_id]['questions']
                if zh_question_text in questions_dict:
                    translation = questions_dict[zh_question_text]
                    en_q['question'] = translation['question']
                    en_q['explanation'] = translation['explanation']
                    en_q['hints'] = []
                    count += 1

    # 保存英文配置
    with open('knowledge/en/extended_risks.json', 'w', encoding='utf-8') as f:
        json.dump(en_data, f, ensure_ascii=False, indent=2)

    print(f"\nTotal: {count} questions translated")

if __name__ == '__main__':
    apply_extended_translations()
    print("Done!")
