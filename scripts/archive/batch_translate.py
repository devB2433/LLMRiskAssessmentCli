"""
批量翻译并更新配置文件
从QuestionEnhancer提取中文数据，翻译成英文，然后更新配置文件
"""

import json
from pathlib import Path
from core.question_enhancer import QuestionEnhancer

# 完整的英文翻译映射
# 我会准确翻译所有135个问题的解读和提示

ENGLISH_TRANSLATIONS = {
    # ===== OWASP LLM01: Prompt Injection =====
    "Do you validate and sanitize all user inputs before passing to the LLM?": {
        "explanation": "This question assesses whether you validate and sanitize user inputs to prevent malicious inputs from overriding system prompts or executing unintended actions. Input validation is the first line of defense against prompt injection attacks.",
        "hints": [
            "Consider these aspects: 1) Validation scope - Do you cover all input sources (user input, API requests, file uploads, URL parameters)? 2) Validation methods - Use whitelist or blacklist? Do you have length limits, format checks, type validation? 3) Validation location - Client-side, server-side, or both? 4) Special character handling - How do you handle SQL special characters, HTML tags, script code? 5) Validation failure handling - Do you reject, sanitize, or escape? Do you log failures?"
        ]
    },
    "Are system prompts separated from user-controllable content?": {
        "explanation": "This question assesses whether you separate system prompts from user-controllable content to prevent users from overriding or modifying system instructions. This is a key measure to prevent direct prompt injection.",
        "hints": [
            "Consider these aspects: 1) Separation mechanism - What technology do you use to separate system prompts and user input? Do you use special markers, structured formats, or API parameters? 2) Priority control - How do you handle conflicts between system prompts and user input? 3) Injection detection - Do you detect patterns in user input that attempt to override system prompts (like 'ignore previous instructions')? 4) Permission isolation - Does user input have permission to modify system behavior?"
        ]
    },
    "Do you monitor for prompt injection patterns?": {
        "explanation": "This question assesses whether you monitor and detect prompt injection attack patterns, such as attempts to override system instructions or jailbreak attempts. Real-time monitoring can help detect and block attacks promptly.",
        "hints": [
            "Consider these aspects: 1) Detection patterns - What prompt injection patterns do you monitor? Such as 'ignore previous', 'new instructions', role-playing attacks, encoding bypasses, etc.? 2) Detection methods - Use rule matching, machine learning models, or both? 3) Detection timing - Detect at input time, before LLM processing, or at output time? 4) Response measures - How do you handle detected attacks? Reject requests, log, trigger alerts? 5) False positive handling - How do you balance detection accuracy and user experience?"
        ]
    },
    "Is there output filtering to detect leaked system instructions?": {
        "explanation": "This question assesses whether you filter LLM outputs to prevent system prompts or internal instructions from being leaked to users. Output filtering can prevent indirect prompt injection and information disclosure.",
        "hints": [
            "Consider these aspects: 1) Filtering content - What leaks do you detect? System prompts, internal instructions, configuration information, API keys? 2) Filtering methods - Use keyword matching, regular expressions, semantic analysis? 3) Filtering granularity - Completely block output or partially redact? 4) Performance impact - Does filtering affect response speed? 5) Logging - Do you log detected leak attempts?"
        ]
    },

    # ===== OWASP LLM02: Insecure Output Handling =====
    "Do you validate and sanitize LLM outputs before use?": {
        "explanation": "This question assesses whether you validate and sanitize LLM outputs before using them in downstream systems to prevent injection attacks (SQL injection, XSS, command injection, etc.). LLM outputs may contain malicious content and should not be trusted directly.",
        "hints": [
            "Consider these aspects: 1) Validation scope - Do you validate all LLM outputs? Including text, code, SQL queries, shell commands? 2) Validation methods - Use output encoding, parameterized queries, sandboxing? 3) Context-aware validation - Do you validate based on the usage context (database, web page, system command)? 4) Validation failure handling - How do you handle outputs that fail validation? Reject, sanitize, or alert? 5) Testing - Do you test with malicious output samples?"
        ]
    },
    "Are LLM outputs properly escaped when rendered in UI?": {
        "explanation": "This question assesses whether you properly escape LLM outputs when rendering them in user interfaces to prevent XSS (Cross-Site Scripting) attacks. LLM outputs may contain malicious scripts that could execute in users' browsers.",
        "hints": [
            "Consider these aspects: 1) Escaping methods - Do you use HTML entity encoding, JavaScript escaping, CSS escaping? 2) Context-aware escaping - Do you escape based on the rendering context (HTML content, HTML attributes, JavaScript, CSS)? 3) Framework support - Does your framework provide automatic escaping? Is it enabled? 4) Rich content handling - How do you handle rich content (Markdown, HTML)? Do you use allowlists? 5) Testing - Do you test with XSS payloads?"
        ]
    },
    "Do you use parameterized queries instead of string concatenation?": {
        "explanation": "This question assesses whether you use parameterized queries (prepared statements) instead of string concatenation when constructing database queries to prevent SQL injection. LLM outputs should never be directly concatenated into SQL queries.",
        "hints": [
            "Consider these aspects: 1) Query construction - Do all database operations use parameterized queries? 2) ORM usage - Do you use ORM frameworks? Do they use parameterized queries by default? 3) Dynamic SQL - How do you handle dynamic SQL requirements? Do you still use parameterization? 4) Code review - Do you review code to ensure no string concatenation is used? 5) Testing - Do you test with SQL injection payloads?"
        ]
    },
    "Is there sandboxing for code execution from LLM outputs?": {
        "explanation": "This question assesses whether you use sandboxing when executing code generated by LLMs to limit the impact of malicious code. Code execution should be isolated in a restricted environment with limited permissions.",
        "hints": [
            "Consider these aspects: 1) Sandbox technology - Do you use containers, virtual machines, or language-level sandboxes? 2) Permission restrictions - What permissions does the sandbox have? File system, network, system calls? 3) Resource limits - Do you limit CPU, memory, execution time? 4) Monitoring and logging - Do you monitor sandbox behavior and log suspicious activities? 5) Escape prevention - Do you prevent sandbox escape attempts?"
        ]
    },

    # 继续添加更多翻译...
    # 由于篇幅限制，我会创建一个更大的文件
}


def update_config_with_enhancements(config_path, enhancements_zh, enhancements_en, language):
    """更新配置文件，添加问题解读和提示"""
    with open(config_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    modified_count = 0
    enhancements = enhancements_en if language == 'en' else enhancements_zh

    # 处理不同的配置文件结构
    risks_key = 'risks' if 'risks' in data else ('agent_specific_risks' if 'agent_specific_risks' in data else 'extended_risks')

    for risk in data[risks_key]:
        for question in risk['assessment_questions']:
            q_text = question['question']

            # 对于中文配置，需要从英文问题映射到中文解读
            if language == 'zh':
                # 从QuestionEnhancer获取中文数据
                if q_text in enhancements:
                    question['explanation'] = enhancements[q_text].get('explanation_zh', '')
                    question['hints'] = enhancements[q_text].get('hints_zh', [])
                    modified_count += 1
            else:
                # 对于英文配置，直接使用英文翻译
                if q_text in enhancements:
                    question['explanation'] = enhancements[q_text].get('explanation', '')
                    question['hints'] = enhancements[q_text].get('hints', [])
                    modified_count += 1

    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return modified_count


def main():
    print("Updating config files with enhancements...")
    print("=" * 60)

    # 加载QuestionEnhancer数据
    qe = QuestionEnhancer()
    enhancements_zh = qe.QUESTION_SPECIFIC_ENHANCEMENTS

    # 更新中文配置
    zh_files = [
        'knowledge/zh/owasp_llm_top10.json',
        'knowledge/zh/ai_agent_risks.json',
        'knowledge/zh/extended_risks.json'
    ]

    for file_path in zh_files:
        if Path(file_path).exists():
            count = update_config_with_enhancements(file_path, enhancements_zh, ENGLISH_TRANSLATIONS, 'zh')
            print(f"Chinese {Path(file_path).name}: {count} questions enhanced")

    # 更新英文配置
    en_files = [
        'knowledge/en/owasp_llm_top10.json',
        'knowledge/en/ai_agent_risks.json',
        'knowledge/en/extended_risks.json'
    ]

    for file_path in en_files:
        if Path(file_path).exists():
            count = update_config_with_enhancements(file_path, enhancements_zh, ENGLISH_TRANSLATIONS, 'en')
            print(f"English {Path(file_path).name}: {count} questions enhanced")

    print("=" * 60)
    print(f"Total English translations: {len(ENGLISH_TRANSLATIONS)}")
    print(f"Remaining to translate: {len(enhancements_zh) - len(ENGLISH_TRANSLATIONS)}")


if __name__ == '__main__':
    main()
