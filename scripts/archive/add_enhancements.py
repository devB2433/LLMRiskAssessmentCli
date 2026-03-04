"""
为配置文件添加问题解读和提示
"""

import json
from pathlib import Path

# 中文问题解读和提示
ZH_ENHANCEMENTS = {
    # LLM01 - Prompt Injection
    "是否在传递给LLM之前验证和清理所有用户输入？": {
        "explanation": "这个问题评估您是否对用户输入进行验证和清理，防止恶意输入覆盖系统提示或执行非预期操作。输入验证是防御提示注入攻击的第一道防线。",
        "hints": [
            "考虑验证范围：是否覆盖所有输入源（用户输入、API请求、文件上传、URL参数）？",
            "考虑验证方法：使用白名单还是黑名单？是否有长度限制、格式检查、类型验证？",
            "考虑特殊字符处理：如何处理SQL特殊字符、HTML标签、脚本代码？"
        ]
    },
    "系统提示是否与用户可控内容分离？": {
        "explanation": "这个问题评估您是否将系统提示与用户可控内容分离，防止用户输入覆盖或修改系统指令。这是防止直接提示注入的关键措施。",
        "hints": [
            "使用什么技术分离系统提示和用户输入？",
            "当系统提示和用户输入冲突时如何处理？",
            "是否检测用户输入中试图覆盖系统提示的模式？"
        ]
    },
    # 可以继续添加更多...
}

# 英文问题解读和提示
EN_ENHANCEMENTS = {
    # LLM01 - Prompt Injection
    "Do you validate and sanitize all user inputs before passing to the LLM?": {
        "explanation": "This question assesses whether you validate and sanitize user inputs to prevent malicious inputs from overriding system prompts or executing unintended actions. Input validation is the first line of defense against prompt injection attacks.",
        "hints": [
            "Consider validation scope: Do you cover all input sources (user input, API requests, file uploads, URL parameters)?",
            "Consider validation methods: Use whitelist or blacklist? Do you have length limits, format checks, type validation?",
            "Consider special character handling: How do you handle SQL special characters, HTML tags, script code?"
        ]
    },
    "Are system prompts separated from user-controllable content?": {
        "explanation": "This question assesses whether you separate system prompts from user-controllable content to prevent users from overriding or modifying system instructions. This is a key measure to prevent direct prompt injection.",
        "hints": [
            "What technology do you use to separate system prompts and user input?",
            "How do you handle conflicts between system prompts and user input?",
            "Do you detect patterns in user input that attempt to override system prompts?"
        ]
    },
    # Add more...
}


def add_enhancements_to_config(config_path, enhancements):
    """为配置文件添加问题解读和提示"""
    with open(config_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    modified_count = 0

    for risk in data.get('risks', data.get('agent_specific_risks', data.get('extended_risks', []))):
        for question in risk['assessment_questions']:
            q_text = question['question']
            if q_text in enhancements:
                question['explanation'] = enhancements[q_text]['explanation']
                question['hints'] = enhancements[q_text]['hints']
                modified_count += 1

    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return modified_count


def main():
    print("Adding explanations and hints to config files...")
    print("=" * 60)

    # 中文配置
    zh_owasp = Path('knowledge/zh/owasp_llm_top10.json')
    if zh_owasp.exists():
        count = add_enhancements_to_config(zh_owasp, ZH_ENHANCEMENTS)
        print(f"Chinese OWASP: {count} questions enhanced")

    # 英文配置
    en_owasp = Path('knowledge/en/owasp_llm_top10.json')
    if en_owasp.exists():
        count = add_enhancements_to_config(en_owasp, EN_ENHANCEMENTS)
        print(f"English OWASP: {count} questions enhanced")

    print("=" * 60)
    print("Note: Only sample questions have been enhanced.")
    print("You need to add more enhancements for all 135 questions.")


if __name__ == '__main__':
    main()
