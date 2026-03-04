"""
生成完整的新格式配置文件
为所有问题添加中文翻译和定制化答案选项
"""

import json

# 问题翻译映射
QUESTION_TRANSLATIONS = {
    # LLM01 - Prompt Injection
    "Do you validate and sanitize all user inputs before passing to the LLM?": "是否在传递给LLM之前验证和清理所有用户输入？",
    "Are system prompts separated from user-controllable content?": "系统提示是否与用户可控内容分离？",
    "Do you monitor for prompt injection patterns?": "是否监控提示注入模式？",
    "Is there output filtering to detect leaked system instructions?": "是否有输出过滤来检测泄露的系统指令？",

    # LLM02 - Insecure Output Handling
    "Do you validate and sanitize LLM outputs before use?": "是否在使用前验证和清理LLM输出？",
    "Are LLM outputs properly escaped when rendered in UI?": "在UI中渲染时是否正确转义LLM输出？",
    "Do you use parameterized queries instead of string concatenation?": "是否使用参数化查询而非字符串拼接？",
    "Is there sandboxing for code execution from LLM outputs?": "是否对LLM输出的代码执行进行沙箱隔离？",

    # LLM03 - Training Data Poisoning
    "Do you validate the source and integrity of training data?": "是否验证训练数据的来源和完整性？",
    "Is there a review process for fine-tuning datasets?": "是否有微调数据集的审查流程？",
    "Do you monitor for unexpected model behavior changes?": "是否监控模型行为的异常变化？",
    "Are there controls on who can fine-tune models?": "是否控制谁可以微调模型？",

    # LLM04 - Model Denial of Service
    "Are there rate limits on API requests?": "是否对API请求设置速率限制？",
    "Do you enforce maximum input/output token limits?": "是否强制执行最大输入/输出token限制？",
    "Is there timeout protection for long-running requests?": "是否对长时间运行的请求设置超时保护？",
    "Do you monitor and alert on resource usage spikes?": "是否监控资源使用峰值并告警？",

    # LLM05 - Supply Chain Vulnerabilities
    "Do you verify the source of all models and plugins?": "是否验证所有模型和插件的来源？",
    "Is there a process for vetting third-party components?": "是否有审查第三方组件的流程？",
    "Do you maintain an inventory of dependencies?": "是否维护依赖项清单？",
    "Are third-party components isolated/sandboxed?": "第三方组件是否被隔离/沙箱化？",

    # LLM06 - Sensitive Information Disclosure
    "Do you scan outputs for sensitive information?": "是否扫描输出中的敏感信息？",
    "Is PII filtered from training data?": "是否从训练数据中过滤PII？",
    "Are there controls preventing credential exposure?": "是否有防止凭证泄露的控制措施？",
    "Do you log and audit data access?": "是否记录和审计数据访问？",

    # LLM07 - Insecure Plugin Design
    "Do plugins follow least privilege principle?": "插件是否遵循最小权限原则？",
    "Is there input validation for all plugin parameters?": "是否对所有插件参数进行输入验证？",
    "Are sensitive plugin operations authenticated?": "敏感插件操作是否需要认证？",
    "Do you audit and review plugin permissions regularly?": "是否定期审计和审查插件权限？",

    # LLM08 - Excessive Agency
    "Are critical actions subject to human approval?": "关键操作是否需要人工审批？",
    "Do you limit the scope of autonomous actions?": "是否限制自主操作的范围？",
    "Is there an audit trail for all agent actions?": "是否有所有Agent操作的审计日志？",
    "Can autonomous actions be rolled back?": "自主操作是否可以回滚？",

    # LLM09 - Overreliance
    "Are LLM outputs verified before critical use?": "在关键使用前是否验证LLM输出？",
    "Is there human oversight for important decisions?": "重要决策是否有人工监督？",
    "Do you communicate LLM limitations to users?": "是否向用户说明LLM的局限性？",
    "Are there fallback processes when LLM fails?": "LLM失败时是否有备用流程？",

    # LLM10 - Model Theft
    "Are there protections against model extraction?": "是否有防止模型提取的保护措施？",
    "Do you monitor for suspicious query patterns?": "是否监控可疑的查询模式？",
    "Are model files access-controlled?": "模型文件是否有访问控制？",
    "Is there watermarking or fingerprinting?": "是否有水印或指纹技术？",
}

# 定制化答案选项模板
ANSWER_TEMPLATES = {
    "validation": [
        {
            "value": "comprehensive",
            "label": "Yes, comprehensive validation",
            "label_zh": "是，全面验证",
            "description": "All inputs validated with whitelist patterns, length limits, and special character filtering",
            "description_zh": "所有输入都使用白名单模式、长度限制和特殊字符过滤进行验证",
            "score_impact": 1.0
        },
        {
            "value": "basic",
            "label": "Yes, basic validation",
            "label_zh": "是，基础验证",
            "description": "Basic input validation like length limits and type checking",
            "description_zh": "基础输入验证，如长度限制和类型检查",
            "score_impact": 0.5
        },
        {
            "value": "partial",
            "label": "Partial validation",
            "label_zh": "部分验证",
            "description": "Only some inputs are validated",
            "description_zh": "仅验证部分输入",
            "score_impact": 0.2
        },
        {
            "value": "no",
            "label": "No validation",
            "label_zh": "无验证",
            "score_impact": -1.0
        },
        {
            "value": "unknown",
            "label": "Unknown / Not sure",
            "label_zh": "不确定",
            "score_impact": -0.5
        },
        {
            "value": "custom",
            "label": "Custom input...",
            "label_zh": "自定义输入...",
            "description": "Enter your own answer",
            "description_zh": "输入您自己的答案",
            "score_impact": 0.0
        }
    ],
    "yes_no_detailed": [
        {
            "value": "yes_comprehensive",
            "label": "Yes, comprehensively implemented",
            "label_zh": "是，全面实施",
            "score_impact": 1.0
        },
        {
            "value": "yes_basic",
            "label": "Yes, basically implemented",
            "label_zh": "是，基本实施",
            "score_impact": 0.6
        },
        {
            "value": "no",
            "label": "No, not implemented",
            "label_zh": "否，未实施",
            "score_impact": -1.0
        },
        {
            "value": "unknown",
            "label": "Unknown / Not sure",
            "label_zh": "不确定",
            "score_impact": -0.5
        },
        {
            "value": "custom",
            "label": "Custom input...",
            "label_zh": "自定义输入...",
            "score_impact": 0.0
        }
    ],
    "monitoring": [
        {
            "value": "realtime_automated",
            "label": "Yes, real-time automated monitoring",
            "label_zh": "是，实时自动监控",
            "description": "Automated detection with real-time alerts",
            "description_zh": "自动检测并实时告警",
            "score_impact": 1.0
        },
        {
            "value": "periodic_review",
            "label": "Yes, periodic manual review",
            "label_zh": "是，定期人工审查",
            "description": "Regular manual review of logs",
            "description_zh": "定期人工审查日志",
            "score_impact": 0.4
        },
        {
            "value": "no_monitoring",
            "label": "No monitoring",
            "label_zh": "无监控",
            "score_impact": -1.0
        },
        {
            "value": "unknown",
            "label": "Unknown / Not sure",
            "label_zh": "不确定",
            "score_impact": -0.5
        },
        {
            "value": "custom",
            "label": "Custom input...",
            "label_zh": "自定义输入...",
            "score_impact": 0.0
        }
    ],
    "yes_no_simple": [
        {
            "value": "yes",
            "label": "Yes",
            "label_zh": "是",
            "score_impact": 1.0
        },
        {
            "value": "no",
            "label": "No",
            "label_zh": "否",
            "score_impact": -1.0
        },
        {
            "value": "unknown",
            "label": "Unknown / Not sure",
            "label_zh": "不确定",
            "score_impact": -0.5
        },
        {
            "value": "custom",
            "label": "Custom input...",
            "label_zh": "自定义输入...",
            "score_impact": 0.0
        }
    ],
    "process": [
        {
            "value": "formal_documented",
            "label": "Yes, formal documented process",
            "label_zh": "是，有正式文档化流程",
            "score_impact": 1.0
        },
        {
            "value": "informal",
            "label": "Yes, informal process",
            "label_zh": "是，有非正式流程",
            "score_impact": 0.5
        },
        {
            "value": "no_process",
            "label": "No process",
            "label_zh": "无流程",
            "score_impact": -1.0
        },
        {
            "value": "unknown",
            "label": "Unknown / Not sure",
            "label_zh": "不确定",
            "score_impact": -0.5
        },
        {
            "value": "custom",
            "label": "Custom input...",
            "label_zh": "自定义输入...",
            "score_impact": 0.0
        }
    ]
}

# 为每个问题指定答案模板类型
QUESTION_ANSWER_TYPES = {
    "Do you validate and sanitize all user inputs before passing to the LLM?": "validation",
    "Are system prompts separated from user-controllable content?": "yes_no_detailed",
    "Do you monitor for prompt injection patterns?": "monitoring",
    "Is there output filtering to detect leaked system instructions?": "yes_no_detailed",

    "Do you validate and sanitize LLM outputs before use?": "validation",
    "Are LLM outputs properly escaped when rendered in UI?": "yes_no_detailed",
    "Do you use parameterized queries instead of string concatenation?": "yes_no_simple",
    "Is there sandboxing for code execution from LLM outputs?": "yes_no_detailed",

    "Do you validate the source and integrity of training data?": "validation",
    "Is there a review process for fine-tuning datasets?": "process",
    "Do you monitor for unexpected model behavior changes?": "monitoring",
    "Are there controls on who can fine-tune models?": "yes_no_simple",

    "Are there rate limits on API requests?": "yes_no_simple",
    "Do you enforce maximum input/output token limits?": "yes_no_simple",
    "Is there timeout protection for long-running requests?": "yes_no_simple",
    "Do you monitor and alert on resource usage spikes?": "monitoring",

    "Do you verify the source of all models and plugins?": "yes_no_detailed",
    "Is there a process for vetting third-party components?": "process",
    "Do you maintain an inventory of dependencies?": "yes_no_simple",
    "Are third-party components isolated/sandboxed?": "yes_no_detailed",

    "Do you scan outputs for sensitive information?": "yes_no_detailed",
    "Is PII filtered from training data?": "yes_no_simple",
    "Are there controls preventing credential exposure?": "yes_no_simple",
    "Do you log and audit data access?": "yes_no_simple",

    "Do plugins follow least privilege principle?": "yes_no_simple",
    "Is there input validation for all plugin parameters?": "validation",
    "Are sensitive plugin operations authenticated?": "yes_no_simple",
    "Do you audit and review plugin permissions regularly?": "yes_no_simple",

    "Are critical actions subject to human approval?": "yes_no_simple",
    "Do you limit the scope of autonomous actions?": "yes_no_simple",
    "Is there an audit trail for all agent actions?": "yes_no_simple",
    "Can autonomous actions be rolled back?": "yes_no_simple",

    "Are LLM outputs verified before critical use?": "yes_no_simple",
    "Is there human oversight for important decisions?": "yes_no_simple",
    "Do you communicate LLM limitations to users?": "yes_no_simple",
    "Are there fallback processes when LLM fails?": "yes_no_simple",

    "Are there protections against model extraction?": "yes_no_detailed",
    "Do you monitor for suspicious query patterns?": "monitoring",
    "Are model files access-controlled?": "yes_no_simple",
    "Is there watermarking or fingerprinting?": "yes_no_simple",
}

def convert_to_v2_format():
    """转换配置文件到v2格式"""
    # 读取原始文件
    with open('knowledge/owasp_llm_top10.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 创建新格式
    new_data = {
        "version": "2.0",
        "last_updated": "2026-03-04",
        "description": "OWASP LLM Top 10 with enhanced question format",
        "risks": []
    }

    # 转换每个风险
    for risk in data['risks']:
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

        # 转换每个问题
        for question in risk['assessment_questions']:
            question_zh = QUESTION_TRANSLATIONS.get(question, question)
            answer_type = QUESTION_ANSWER_TYPES.get(question, "yes_no_simple")
            answer_options = ANSWER_TEMPLATES[answer_type]

            new_question = {
                "question": question,
                "question_zh": question_zh,
                "answer_options": answer_options
            }
            new_risk['assessment_questions'].append(new_question)

        new_data['risks'].append(new_risk)

    # 保存新文件
    with open('knowledge/owasp_llm_top10_v2_complete.json', 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)

    print("OWASP LLM Top 10 v2 配置文件已生成")
    print(f"包含 {len(new_data['risks'])} 个风险")
    total_questions = sum(len(r['assessment_questions']) for r in new_data['risks'])
    print(f"包含 {total_questions} 个问题")

if __name__ == "__main__":
    convert_to_v2_format()
