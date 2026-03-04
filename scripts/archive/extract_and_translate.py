"""
提取QuestionEnhancer的数据并添加到配置文件
同时生成英文翻译
"""

import json
from pathlib import Path
from core.question_enhancer import QuestionEnhancer

# 英文翻译映射
TRANSLATIONS = {
    # LLM01 - Prompt Injection
    "是否在传递给LLM之前验证和清理所有用户输入？": {
        "explanation": "This question assesses whether you validate and sanitize user inputs to prevent malicious inputs from overriding system prompts or executing unintended actions. Input validation is the first line of defense against prompt injection attacks.",
        "hints": [
            "Consider these aspects: 1) Validation scope - Do you cover all input sources (user input, API requests, file uploads, URL parameters)? 2) Validation methods - Use whitelist or blacklist? Do you have length limits, format checks, type validation? 3) Special character handling - How do you handle SQL special characters, HTML tags, script code? 4) Validation failure handling - Do you reject, sanitize, or escape? Do you log failures? 5) Validation location - Client-side, server-side, or both?"
        ]
    },
    "系统提示是否与用户可控内容分离？": {
        "explanation": "This question assesses whether you separate system prompts from user-controllable content to prevent users from overriding or modifying system instructions. This is a key measure to prevent direct prompt injection.",
        "hints": [
            "Consider these aspects: 1) Separation mechanism - What technology do you use to separate system prompts and user input? Do you use special markers, structured formats, or API parameters? 2) Priority control - How do you handle conflicts between system prompts and user input? 3) Injection detection - Do you detect patterns in user input that attempt to override system prompts (like 'ignore previous instructions')? 4) Permission isolation - Does user input have permission to modify system behavior?"
        ]
    },
    "是否监控提示注入模式？": {
        "explanation": "This question assesses whether you monitor and detect prompt injection attack patterns, such as attempts to override system instructions or jailbreak attempts. Real-time monitoring can help detect and block attacks in time.",
        "hints": [
            "Consider these aspects: 1) Detection patterns - What prompt injection patterns do you monitor? Such as 'ignore previous', 'new instructions', role-playing attacks, encoding bypasses, etc.? 2) Detection methods - Use rule matching, machine learning models, or both? 3) Detection timing - Detect at input time, before LLM processing, or at output time? 4) Response measures - How do you handle detected attacks? Reject requests, log, trigger alerts? 5) False positive handling - How do you balance detection accuracy and user experience?"
        ]
    },
    "是否有输出过滤来检测泄露的系统指令？": {
        "explanation": "This question assesses whether you filter LLM outputs to prevent system prompts or internal instructions from being leaked to users. Output filtering can prevent indirect prompt injection and information disclosure.",
        "hints": [
            "Consider these aspects: 1) Filtering scope - What content do you filter? System prompts, API keys, internal paths, sensitive data? 2) Filtering methods - Use keyword matching, pattern recognition, or machine learning? 3) Filtering timing - Filter before returning to users or during LLM generation? 4) Handling filtered content - Replace, redact, or reject the entire response? 5) Logging and alerting - Do you log filtered content and trigger security alerts?"
        ]
    },
}

def extract_and_translate():
    """提取QuestionEnhancer数据并生成翻译"""
    qe = QuestionEnhancer()

    # 统计
    total = len(qe.QUESTION_SPECIFIC_ENHANCEMENTS)
    translated = len(TRANSLATIONS)

    print(f"Total questions: {total}")
    print(f"Translated: {translated}")
    print(f"Remaining: {total - translated}")
    print()

    # 生成需要翻译的问题列表
    remaining_questions = []
    for q_en, data in qe.QUESTION_SPECIFIC_ENHANCEMENTS.items():
        if q_en not in TRANSLATIONS:
            remaining_questions.append({
                'question_en': q_en,
                'explanation_zh': data.get('explanation_zh', ''),
                'hints_zh': data.get('hints_zh', [])
            })

    # 保存到文件供翻译
    if remaining_questions:
        with open('questions_to_translate.json', 'w', encoding='utf-8') as f:
            json.dump(remaining_questions, f, ensure_ascii=False, indent=2)
        print(f"Saved {len(remaining_questions)} questions to translate to: questions_to_translate.json")

    return qe.QUESTION_SPECIFIC_ENHANCEMENTS

if __name__ == '__main__':
    extract_and_translate()
