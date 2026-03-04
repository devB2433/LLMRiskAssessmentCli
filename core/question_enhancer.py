"""Enhanced question structure with question-specific explanations."""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class EnhancedQuestion:
    """Enhanced question with explanation and examples."""
    question: str
    question_zh: str
    explanation: str  # 为什么要问这个问题
    explanation_zh: str
    examples: List[str]  # 好的答案示例
    examples_zh: List[str]
    hints: List[str]  # 回答提示
    hints_zh: List[str]
    category: str  # 问题类别（用于智能跳过）


class QuestionEnhancer:
    """Enhances questions with additional context."""

    # 问题特定增强 - 每个问题都有自己的说明和提示
    QUESTION_SPECIFIC_ENHANCEMENTS = {
        # ===== OWASP LLM01: Prompt Injection =====
        "Do you validate and sanitize all user inputs before passing to the LLM?": {
            "explanation_zh": "这个问题评估您是否对用户输入进行验证和清理，防止恶意输入覆盖系统提示或执行非预期操作。输入验证是防御提示注入攻击的第一道防线。",
            "category": "input_validation",
            "hints_zh": [
                "请从以下方面思考：1) 验证范围 - 是否覆盖用户输入、API请求、文件上传、URL参数等所有输入源？2) 验证方法 - 使用白名单还是黑名单？是否有长度限制、格式检查、类型验证？3) 验证位置 - 在客户端、服务器端还是两者都有？4) 特殊字符处理 - 如何处理SQL特殊字符、HTML标签、脚本代码？5) 验证失败处理 - 是拒绝、清理还是转义？是否记录日志？"
            ]
        },
        "Are system prompts separated from user-controllable content?": {
            "explanation_zh": "这个问题评估您是否将系统提示与用户可控内容分离，防止用户输入覆盖或修改系统指令。这是防止直接提示注入的关键措施。",
            "category": "access_control",
            "hints_zh": [
                "请从以下方面思考：1) 分离机制 - 使用什么技术分离系统提示和用户输入？是否使用特殊标记、结构化格式或API参数？2) 优先级控制 - 当系统提示和用户输入冲突时，如何处理？3) 注入检测 - 是否检测用户输入中试图覆盖系统提示的模式（如'ignore previous instructions'）？4) 权限隔离 - 用户输入是否有权限修改系统行为？"
            ]
        },
        "Do you monitor for prompt injection patterns?": {
            "explanation_zh": "这个问题评估您是否监控和检测提示注入攻击模式，如试图覆盖系统指令、越狱尝试等。实时监控可以及时发现和阻止攻击。",
            "category": "monitoring",
            "hints_zh": [
                "请从以下方面思考：1) 检测模式 - 监控哪些提示注入模式？如'ignore previous'、'new instructions'、角色扮演攻击、编码绕过等？2) 检测方法 - 使用规则匹配、机器学习模型还是两者结合？3) 检测时机 - 在输入时、LLM处理前还是输出时检测？4) 响应措施 - 检测到攻击后如何处理？拒绝请求、记录日志、触发告警？5) 误报处理 - 如何平衡检测准确性和用户体验？"
            ]
        },
        "Is there output filtering to detect leaked system instructions?": {
            "explanation_zh": "这个问题评估您是否过滤LLM输出，防止系统提示或内部指令泄露给用户。输出过滤可以防止间接提示注入和信息泄露。",
            "category": "output_handling",
            "hints_zh": [
                "请从以下方面思考：1) 过滤内容 - 检测哪些泄露？系统提示、内部指令、配置信息、API密钥？2) 过滤方法 - 使用关键词匹配、正则表达式、语义分析？3) 过滤粒度 - 完全阻止输出还是部分脱敏？4) 性能影响 - 过滤是否影响响应速度？5) 日志记录 - 是否记录检测到的泄露尝试？"
            ]
        },

        # ===== OWASP LLM02: Insecure Output Handling =====
        "Do you validate and sanitize LLM outputs before use?": {
            "explanation_zh": "这个问题评估您是否将LLM输出视为不可信输入并进行验证和清理，防止XSS、SQL注入等下游攻击。",
            "category": "output_handling",
            "hints_zh": [
                "请从以下方面思考：1) 输出场景 - LLM输出会用在哪里？网页显示、数据库查询、Shell命令、API调用？2) 验证方法 - 是否验证输出格式、长度、内容类型？3) 清理措施 - 如何清理潜在的恶意代码？HTML转义、SQL参数化、命令注入防护？4) 白名单策略 - 是否只允许特定格式的输出？5) 错误处理 - 验证失败时如何处理？"
            ]
        },
        "Are LLM outputs properly escaped when rendered in UI?": {
            "explanation_zh": "这个问题评估您在网页UI中显示LLM输出时是否进行适当的转义，防止跨站脚本攻击(XSS)。",
            "category": "output_handling",
            "hints_zh": [
                "请从以下方面思考：1) 转义方法 - 使用什么转义方法？HTML实体编码、JavaScript转义、CSS转义？2) 转义时机 - 在渲染前还是存储时转义？3) 上下文感知 - 是否根据输出位置（HTML标签、属性、JavaScript、CSS）使用不同转义？4) 框架支持 - 使用的前端框架是否自动转义？5) CSP策略 - 是否实施内容安全策略作为额外防护？"
            ]
        },
        "Do you use parameterized queries instead of string concatenation?": {
            "explanation_zh": "这个问题评估您在数据库操作中是否使用参数化查询而非字符串拼接，防止SQL注入攻击。",
            "category": "output_handling",
            "hints_zh": [
                "请从以下方面思考：1) 查询方式 - 所有数据库查询都使用参数化吗？是否有遗留的字符串拼接代码？2) ORM使用 - 是否使用ORM框架（如SQLAlchemy、Django ORM）自动参数化？3) 动态查询 - 对于动态表名、列名等无法参数化的部分如何处理？4) 存储过程 - 是否使用存储过程？存储过程内部是否也参数化？5) 代码审查 - 是否有代码审查流程确保不引入字符串拼接查询？"
            ]
        },
        "Is there sandboxing for code execution from LLM outputs?": {
            "explanation_zh": "这个问题评估您在执行LLM生成的代码时是否使用沙箱隔离，防止恶意代码影响系统。",
            "category": "access_control",
            "hints_zh": [
                "请从以下方面思考：1) 沙箱类型 - 使用什么沙箱技术？容器（Docker）、虚拟机、进程隔离、语言级沙箱（如Python的RestrictedPython）？2) 资源限制 - 是否限制CPU、内存、磁盘、网络使用？3) 权限控制 - 沙箱内代码有哪些权限？能否访问文件系统、网络、系统调用？4) 超时机制 - 是否有执行超时限制？5) 监控审计 - 是否监控沙箱内的活动？"
            ]
        },

        # ===== OWASP LLM03: Training Data Poisoning =====
        "Do you validate the source and integrity of training data?": {
            "explanation_zh": "这个问题评估您是否验证训练数据的来源和完整性，防止恶意数据污染模型。",
            "category": "data_protection",
            "hints_zh": [
                "请从以下方面思考：1) 来源验证 - 如何验证数据来源？是否有可信来源白名单？2) 完整性检查 - 使用什么方法验证数据完整性？哈希校验、数字签名？3) 数据溯源 - 是否记录数据来源和处理历史？4) 异常检测 - 是否检测训练数据中的异常模式？5) 人工审查 - 是否有人工审查流程？"
            ]
        },
        "Is there a review process for fine-tuning datasets?": {
            "explanation_zh": "这个问题评估您在微调模型前是否审查数据集，防止引入偏见、后门或有害内容。",
            "category": "testing",
            "hints_zh": []  # 简单的流程问题，不需要详细提示
        },
        "Do you monitor for unexpected model behavior changes?": {
            "explanation_zh": "这个问题评估您是否监控模型行为变化，及时发现训练数据投毒或模型退化。",
            "category": "monitoring",
            "hints_zh": [
                "请从以下方面思考：1) 监控指标 - 监控哪些指标？准确率、偏见度、输出分布、响应时间？2) 基线对比 - 如何建立行为基线？与历史版本对比？3) 异常检测 - 使用什么方法检测异常？统计方法、机器学习？4) 告警机制 - 发现异常后如何告警？阈值设置？5) 回滚机制 - 发现问题后能否快速回滚到之前版本？"
            ]
        },
        "Are there controls on who can fine-tune models?": {
            "explanation_zh": "这个问题评估您是否限制模型微调权限，防止未授权人员引入恶意训练数据。",
            "category": "access_control",
            "hints_zh": []  # 简单的权限问题，不需要详细提示
        },

        # ===== OWASP LLM04: Model Denial of Service =====
        "Are there rate limits on API requests?": {
            "explanation_zh": "这个问题评估您是否实施API请求速率限制，防止恶意用户通过大量请求耗尽资源。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you enforce maximum input/output token limits?": {
            "explanation_zh": "这个问题评估您是否限制输入输出的token数量，防止超长请求导致资源耗尽。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there timeout protection for long-running requests?": {
            "explanation_zh": "这个问题评估您是否为长时间运行的请求设置超时，防止请求无限期占用资源。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you monitor and alert on resource usage spikes?": {
            "explanation_zh": "这个问题评估您是否监控资源使用情况并在异常时告警，及时发现DoS攻击或资源泄漏。",
            "category": "monitoring",
            "hints_zh": [
                "请从以下方面思考：1) 监控资源 - 监控哪些资源？CPU、内存、GPU、API调用次数、成本？2) 告警阈值 - 如何设置告警阈值？基于历史数据、百分位数？3) 告警渠道 - 通过什么渠道告警？邮件、短信、钉钉、PagerDuty？4) 自动响应 - 是否有自动响应机制？如自动限流、扩容？5) 历史分析 - 是否保留历史数据用于趋势分析？"
            ]
        },

        # ===== OWASP LLM05: Supply Chain Vulnerabilities =====
        "Do you verify the source of all models and plugins?": {
            "explanation_zh": "这个问题评估您是否验证所有模型和插件的来源，防止使用被篡改或恶意的第三方组件。",
            "category": "data_protection",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there a process for vetting third-party components?": {
            "explanation_zh": "这个问题评估您是否有审查第三方组件的流程，确保其安全性和可信度。",
            "category": "testing",
            "hints_zh": []  # 简单的流程问题，不需要详细提示
        },
        "Do you maintain an inventory of dependencies?": {
            "explanation_zh": "这个问题评估您是否维护依赖清单（SBOM），便于追踪和管理第三方组件。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are third-party components isolated/sandboxed?": {
            "explanation_zh": "这个问题评估您是否隔离第三方组件，限制其访问权限，防止恶意组件影响系统。",
            "category": "access_control",
            "hints_zh": [
                "请从以下方面思考：1) 隔离方式 - 使用什么隔离技术？容器、虚拟机、进程隔离、权限控制？2) 权限限制 - 第三方组件有哪些权限？能否访问文件系统、网络、数据库？3) 通信控制 - 如何控制第三方组件与系统其他部分的通信？4) 资源限制 - 是否限制第三方组件的资源使用？5) 监控审计 - 是否监控第三方组件的行为？"
            ]
        },

        # ===== OWASP LLM06: Sensitive Information Disclosure =====
        "Do you scan outputs for sensitive information?": {
            "explanation_zh": "这个问题评估您是否扫描LLM输出，检测和防止敏感信息（如PII、密钥）泄露。",
            "category": "output_handling",
            "hints_zh": [
                "请从以下方面思考：1) 扫描内容 - 扫描哪些敏感信息？PII（姓名、身份证、电话）、密钥、密码、信用卡号、内部信息？2) 扫描方法 - 使用什么技术？正则表达式、NER模型、DLP工具？3) 扫描时机 - 在输出前还是输出后扫描？4) 处理方式 - 发现敏感信息后如何处理？阻止输出、脱敏、告警？5) 误报处理 - 如何平衡检测准确性和用户体验？"
            ]
        },
        "Is PII filtered from training data?": {
            "explanation_zh": "这个问题评估您是否从训练数据中过滤个人身份信息(PII)，防止模型记忆和泄露用户隐私。",
            "category": "data_protection",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are there controls preventing credential exposure?": {
            "explanation_zh": "这个问题评估您是否有措施防止API密钥、密码等凭证通过LLM输出泄露。",
            "category": "data_protection",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you log and audit data access?": {
            "explanation_zh": "这个问题评估您是否记录和审计数据访问，便于追踪敏感信息的使用和潜在泄露。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== OWASP LLM07: Insecure Plugin Design =====
        "Do plugins follow least privilege principle?": {
            "explanation_zh": "这个问题评估您的插件是否遵循最小权限原则，只授予完成任务所需的最小权限。",
            "category": "access_control",
            "hints_zh": []  # 简单的原则问题，不需要详细提示
        },
        "Is there input validation for all plugin parameters?": {
            "explanation_zh": "这个问题评估您是否验证所有插件参数，防止恶意输入导致插件被滥用。",
            "category": "input_validation",
            "hints_zh": [
                "请从以下方面思考：1) 验证范围 - 是否验证所有插件参数？包括必需和可选参数？2) 验证方法 - 使用什么验证方法？类型检查、范围验证、格式验证、业务规则验证？3) 参数来源 - 参数来自LLM输出还是用户输入？如何处理不可信来源？4) 错误处理 - 验证失败时如何处理？返回错误、使用默认值、记录日志？5) 注入防护 - 如何防止命令注入、路径遍历等攻击？"
            ]
        },
        "Are sensitive plugin operations authenticated?": {
            "explanation_zh": "这个问题评估您是否对敏感插件操作（如删除、支付）要求额外认证，防止未授权操作。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you audit and review plugin permissions regularly?": {
            "explanation_zh": "这个问题评估您是否定期审查插件权限，确保权限设置合理且没有权限蔓延。",
            "category": "monitoring",
            "hints_zh": []  # 简单的流程问题，不需要详细提示
        },

        # ===== OWASP LLM08: Excessive Agency =====
        "Are critical actions subject to human approval?": {
            "explanation_zh": "这个问题评估您是否对关键操作（如财务交易、数据删除）要求人工审批，防止自动化系统造成不可逆损失。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you limit the scope of autonomous actions?": {
            "explanation_zh": "这个问题评估您是否限制系统的自主操作范围，防止过度自动化带来的风险。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there an audit trail for all agent actions?": {
            "explanation_zh": "这个问题评估您是否记录所有Agent操作的审计日志，便于追溯和问责。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Can autonomous actions be rolled back?": {
            "explanation_zh": "这个问题评估您是否能回滚自动化操作，在发现错误时及时恢复。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== OWASP LLM09: Overreliance =====
        "Are LLM outputs verified before critical use?": {
            "explanation_zh": "这个问题评估您在关键场景使用LLM输出前是否进行验证，防止错误决策。",
            "category": "testing",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there human oversight for important decisions?": {
            "explanation_zh": "这个问题评估您是否对重要决策保持人工监督，避免完全依赖LLM。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you communicate LLM limitations to users?": {
            "explanation_zh": "这个问题评估您是否向用户说明LLM的局限性，设置合理预期，防止过度依赖。",
            "category": "general",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are there fallback processes when LLM fails?": {
            "explanation_zh": "这个问题评估您是否有备用流程，在LLM失败或不可用时保证业务连续性。",
            "category": "general",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== OWASP LLM10: Model Theft =====
        "Are there protections against model extraction?": {
            "explanation_zh": "这个问题评估您是否有措施防止通过API查询逆向工程窃取模型。",
            "category": "access_control",
            "hints_zh": [
                "请从以下方面思考：1) 查询限制 - 是否限制查询频率和数量？2) 输出扰动 - 是否在输出中添加随机性防止精确提取？3) 查询模式检测 - 是否检测系统性探测模式？4) 蜜罐技术 - 是否使用蜜罐检测提取尝试？5) 法律保护 - 是否有服务条款禁止模型提取？"
            ]
        },
        "Do you monitor for suspicious query patterns?": {
            "explanation_zh": "这个问题评估您是否监控可疑的查询模式，及时发现模型窃取尝试。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are model files access-controlled?": {
            "explanation_zh": "这个问题评估您是否对模型文件实施访问控制，防止内部人员窃取。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there watermarking or fingerprinting?": {
            "explanation_zh": "这个问题评估您是否使用水印或指纹技术，便于追踪被窃取的模型。",
            "category": "data_protection",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT01: Tool/API Misuse =====
        "Do you validate all tool/API parameters before execution?": {
            "explanation_zh": "这个问题评估您是否验证Agent调用工具/API的所有参数，防止参数注入或滥用。",
            "category": "input_validation",
            "hints_zh": [
                "请从以下方面思考：1) 验证范围 - 是否验证所有工具参数？包括必需参数、可选参数、嵌套参数？2) 验证方法 - 使用什么验证方法？类型检查、范围验证、格式验证、业务规则验证？3) 上下文验证 - 是否验证参数在当前上下文中是否合理？如文件路径是否在允许范围内？4) 危险操作检测 - 是否检测危险参数组合？如删除系统文件、大额转账？5) 错误处理 - 验证失败时如何处理？拒绝执行、请求人工确认、记录日志？"
            ]
        },
        "Are destructive operations protected by approval workflows?": {
            "explanation_zh": "这个问题评估您是否对破坏性操作（如删除、修改）要求审批流程，防止误操作或恶意操作。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there monitoring for unusual tool usage patterns?": {
            "explanation_zh": "这个问题评估您是否监控异常的工具使用模式，及时发现工具滥用或攻击。",
            "category": "monitoring",
            "hints_zh": [
                "请从以下方面思考：1) 监控模式 - 监控哪些异常模式？高频调用、异常参数组合、工具链攻击、权限提升尝试？2) 检测方法 - 使用什么检测方法？规则引擎、统计分析、机器学习？3) 基线建立 - 如何建立正常使用基线？4) 告警机制 - 发现异常后如何处理？告警、阻止、请求确认？5) 误报处理 - 如何平衡安全性和可用性？"
            ]
        },
        "Do you log all tool/API calls with context?": {
            "explanation_zh": "这个问题评估您是否记录所有工具/API调用及其上下文，便于审计和问题追溯。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT02: Permission Escalation =====
        "Are agent permissions based on least privilege?": {
            "explanation_zh": "这个问题评估您的Agent权限是否遵循最小权限原则，只授予完成任务所需的最小权限。",
            "category": "access_control",
            "hints_zh": []  # 简单的原则问题，不需要详细提示
        },
        "Do you validate permission chains across tool calls?": {
            "explanation_zh": "这个问题评估您是否验证工具调用链的权限，防止通过工具链组合实现权限提升。",
            "category": "access_control",
            "hints_zh": [
                "请从以下方面思考：1) 链式检测 - 是否检测工具调用链？如工具A的输出作为工具B的输入？2) 权限累积 - 是否检测权限逐步累积？3) 上下文验证 - 是否验证每个工具调用在当前上下文中的权限？4) 组合限制 - 是否限制某些工具组合？5) 审计日志 - 是否记录完整的调用链用于审计？"
            ]
        },
        "Is there monitoring for permission escalation attempts?": {
            "explanation_zh": "这个问题评估您是否监控权限提升尝试，及时发现和阻止未授权的权限获取。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are agent roles and permissions regularly audited?": {
            "explanation_zh": "这个问题评估您是否定期审计Agent的角色和权限，确保权限设置合理且没有权限蔓延。",
            "category": "monitoring",
            "hints_zh": []  # 简单的流程问题，不需要详细提示
        },

        # ===== AI AGENT03: Multi-Step Attack Chains =====
        "Do you monitor for suspicious action sequences?": {
            "explanation_zh": "这个问题评估您是否监控可疑的操作序列，检测多步攻击链（如侦察→利用→渗透）。",
            "category": "monitoring",
            "hints_zh": [
                "请从以下方面思考：1) 序列模式 - 监控哪些可疑序列？侦察后立即攻击、数据访问后立即外传？2) 时间窗口 - 在多长时间窗口内关联操作？3) 检测方法 - 使用什么方法检测？规则引擎、序列模式匹配、机器学习？4) 跨会话关联 - 是否关联不同会话的操作？5) 响应措施 - 检测到攻击链后如何处理？"
            ]
        },
        "Is there behavioral analysis across sessions?": {
            "explanation_zh": "这个问题评估您是否跨会话分析Agent行为，检测长期的渐进式攻击。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Can you detect gradual privilege accumulation?": {
            "explanation_zh": "这个问题评估您是否能检测权限的逐步累积，防止通过多次小幅提权最终获得高权限。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are there circuit breakers for anomalous behavior?": {
            "explanation_zh": "这个问题评估您是否有熔断机制，在检测到异常行为时自动停止Agent运行。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT04: Autonomous Decision Risks =====
        "Are critical decisions subject to human approval?": {
            "explanation_zh": "这个问题评估您是否对关键决策（如财务、人事）要求人工审批，防止自动化决策错误。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you use confidence thresholds for autonomous actions?": {
            "explanation_zh": "这个问题评估您是否使用置信度阈值，只在高置信度时自动执行，低置信度时请求人工确认。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there a dry-run mode for testing decisions?": {
            "explanation_zh": "这个问题评估您是否有模拟运行模式，在实际执行前测试决策的影响。",
            "category": "testing",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are all autonomous decisions logged and auditable?": {
            "explanation_zh": "这个问题评估您是否记录所有自动化决策，便于审计和问责。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT05: Context Poisoning =====
        "Do you validate the integrity of agent context?": {
            "explanation_zh": "这个问题评估您是否验证Agent上下文的完整性，防止上下文被篡改或投毒。",
            "category": "data_protection",
            "hints_zh": [
                "请从以下方面思考：1) 完整性检查 - 使用什么方法验证完整性？哈希校验、数字签名、版本控制？2) 来源验证 - 是否验证上下文数据来源？3) 异常检测 - 是否检测上下文中的异常内容？4) 隔离保护 - 是否隔离不同来源的上下文？5) 恢复机制 - 发现篡改后如何恢复？"
            ]
        },
        "Is there protection against context manipulation?": {
            "explanation_zh": "这个问题评估您是否有措施防止恶意用户或攻击者操纵Agent的上下文或记忆。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Can you detect anomalous context changes?": {
            "explanation_zh": "这个问题评估您是否能检测上下文的异常变化，及时发现上下文投毒攻击。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are there mechanisms to reset compromised context?": {
            "explanation_zh": "这个问题评估您是否能重置被污染的上下文，恢复Agent到安全状态。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT06: Data Exfiltration via Tools =====
        "Do you monitor data flows through agent tools?": {
            "explanation_zh": "这个问题评估您是否监控通过Agent工具的数据流，检测数据窃取行为。",
            "category": "monitoring",
            "hints_zh": [
                "请从以下方面思考：1) 监控范围 - 监控哪些数据流？文件上传、邮件发送、API调用、数据库导出？2) 敏感数据识别 - 如何识别敏感数据？数据分类、DLP规则、模式匹配？3) 流量分析 - 是否分析数据流量大小、频率、目的地？4) 异常检测 - 如何检测异常数据流？基线对比、统计分析？5) 阻断机制 - 发现数据窃取后如何阻断？"
            ]
        },
        "Is there DLP for agent-generated outputs?": {
            "explanation_zh": "这个问题评估您是否对Agent生成的输出实施数据丢失防护(DLP)，防止敏感数据泄露。",
            "category": "output_handling",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are sensitive data access patterns monitored?": {
            "explanation_zh": "这个问题评估您是否监控敏感数据的访问模式，检测异常访问和潜在的数据窃取。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you classify and tag sensitive data?": {
            "explanation_zh": "这个问题评估您是否对敏感数据进行分类和标记，便于实施针对性的保护措施。",
            "category": "data_protection",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT07: Goal Misalignment =====
        "Are agent goals clearly defined and measurable?": {
            "explanation_zh": "这个问题评估您的Agent目标是否清晰且可衡量，防止目标模糊导致的错位。",
            "category": "general",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you monitor for goal drift or misalignment?": {
            "explanation_zh": "这个问题评估您是否监控目标漂移或错位，及时发现Agent偏离预期目标。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are there guardrails to prevent harmful shortcuts?": {
            "explanation_zh": "这个问题评估您是否有护栏机制，防止Agent为达成目标采取有害的捷径。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there regular review of agent objectives?": {
            "explanation_zh": "这个问题评估您是否定期审查Agent的目标，确保目标与业务需求保持一致。",
            "category": "monitoring",
            "hints_zh": []  # 简单的流程问题，不需要详细提示
        },

        # ===== AI AGENT08: Interaction Manipulation =====
        "Is the agent clearly identified as non-human?": {
            "explanation_zh": "这个问题评估您是否明确标识Agent为非人类，防止用户混淆和信任滥用。",
            "category": "general",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are there limits on persuasive interactions?": {
            "explanation_zh": "这个问题评估您是否限制Agent的说服能力，防止通过社会工程操纵用户。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you monitor for manipulation attempts?": {
            "explanation_zh": "这个问题评估您是否监控Agent的操纵行为，如诱导用户授予过高权限或泄露凭证。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are users educated about agent capabilities?": {
            "explanation_zh": "这个问题评估您是否教育用户了解Agent的能力和局限，帮助用户建立合理预期。",
            "category": "general",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT09: Resource Exhaustion =====
        "Are there resource limits for agent operations?": {
            "explanation_zh": "这个问题评估您是否对Agent操作设置资源限制（如CPU、内存、API调用次数），防止资源耗尽。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Do you monitor and alert on resource usage?": {
            "explanation_zh": "这个问题评估您是否监控Agent的资源使用并在异常时告警，及时发现资源滥用。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are there circuit breakers for runaway agents?": {
            "explanation_zh": "这个问题评估您是否有熔断机制，在Agent失控（如无限循环）时自动停止。",
            "category": "access_control",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there cost tracking and budgeting?": {
            "explanation_zh": "这个问题评估您是否跟踪Agent的成本并设置预算，防止成本失控。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== AI AGENT10: Inadequate Monitoring =====
        "Do you log all agent actions and decisions?": {
            "explanation_zh": "这个问题评估您是否记录所有Agent的操作和决策，便于审计和问题追溯。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Is there real-time monitoring of agent behavior?": {
            "explanation_zh": "这个问题评估您是否实时监控Agent行为，及时发现异常和安全事件。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Can you explain agent decision-making?": {
            "explanation_zh": "这个问题评估您是否能解释Agent的决策过程，提供可解释性和透明度。",
            "category": "general",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },
        "Are audit trails maintained and reviewable?": {
            "explanation_zh": "这个问题评估您是否维护可审查的审计日志，满足合规要求和事后分析需求。",
            "category": "monitoring",
            "hints_zh": []  # 简单的yes/no问题，不需要详细提示
        },

        # ===== Extended Risks: MODEL01-03 模型安全 =====
        "训练数据来源是否可信？": {
            "explanation_zh": "这个问题评估训练数据的来源可信度，防止恶意数据投毒攻击破坏模型行为。",
            "category": "data_protection",
            "hints_zh": []
        },
        "是否有数据验证和清洗流程？": {
            "explanation_zh": "这个问题评估是否有流程验证和清洗训练数据，过滤恶意或低质量数据。",
            "category": "input_validation",
            "hints_zh": []
        },
        "是否监控模型行为异常？": {
            "explanation_zh": "这个问题评估是否监控模型行为异常，及时发现模型投毒或退化。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否有模型版本控制和回滚机制？": {
            "explanation_zh": "这个问题评估是否能追踪模型版本并在发现问题时回滚到之前的安全版本。",
            "category": "general",
            "hints_zh": []
        },
        "是否测试过对抗样本攻击？": {
            "explanation_zh": "这个问题评估是否测试过对抗样本攻击，验证模型对精心设计的恶意输入的鲁棒性。",
            "category": "testing",
            "hints_zh": []
        },
        "是否有输入验证和异常检测？": {
            "explanation_zh": "这个问题评估是否验证输入并检测异常模式，防止对抗样本攻击。",
            "category": "input_validation",
            "hints_zh": []
        },
        "是否使用对抗训练增强鲁棒性？": {
            "explanation_zh": "这个问题评估是否使用对抗训练技术，通过训练对抗样本提高模型鲁棒性。",
            "category": "general",
            "hints_zh": []
        },
        "模型输出是否包含过多信息？": {
            "explanation_zh": "这个问题评估模型输出是否泄露过多信息，可能被攻击者用于重构训练数据。",
            "category": "output_handling",
            "hints_zh": []
        },
        "是否使用差分隐私技术？": {
            "explanation_zh": "这个问题评估是否使用差分隐私技术保护训练数据，防止模型逆向攻击。",
            "category": "data_protection",
            "hints_zh": []
        },
        "是否限制模型查询频率？": {
            "explanation_zh": "这个问题评估是否限制查询频率，防止攻击者通过大量查询逆向推断训练数据。",
            "category": "access_control",
            "hints_zh": []
        },

        # ===== Extended Risks: OPS01-03 运维风险 =====
        "部署环境是否隔离？": {
            "explanation_zh": "这个问题评估部署环境是否与其他系统隔离，防止横向攻击和权限提升。",
            "category": "access_control",
            "hints_zh": []
        },
        "是否使用容器安全扫描？": {
            "explanation_zh": "这个问题评估是否扫描容器镜像的安全漏洞，确保部署环境安全。",
            "category": "testing",
            "hints_zh": []
        },
        "是否有网络访问控制？": {
            "explanation_zh": "这个问题评估是否实施网络访问控制，限制对AI系统的网络访问。",
            "category": "access_control",
            "hints_zh": []
        },
        "是否定期更新依赖和补丁？": {
            "explanation_zh": "这个问题评估是否定期更新依赖库和安全补丁，修复已知漏洞。",
            "category": "general",
            "hints_zh": []
        },
        "是否监控模型性能指标？": {
            "explanation_zh": "这个问题评估是否监控模型性能指标（如准确率、延迟），及时发现性能下降。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否有异常行为告警？": {
            "explanation_zh": "这个问题评估是否有异常行为告警机制，在检测到异常时及时通知。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否记录所有API调用？": {
            "explanation_zh": "这个问题评估是否记录所有API调用，便于审计和问题追溯。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否有实时监控仪表板？": {
            "explanation_zh": "这个问题评估是否有实时监控仪表板，可视化系统状态和关键指标。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否监控模型性能变化？": {
            "explanation_zh": "这个问题评估是否监控模型性能随时间的变化，检测模型漂移。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否有模型重训练机制？": {
            "explanation_zh": "这个问题评估是否有机制在检测到模型漂移时重新训练模型。",
            "category": "general",
            "hints_zh": []
        },
        "是否跟踪数据分布变化？": {
            "explanation_zh": "这个问题评估是否跟踪输入数据分布的变化，这是导致模型漂移的主要原因。",
            "category": "monitoring",
            "hints_zh": []
        },

        # ===== Extended Risks: PRIVACY01-02, COMPLIANCE01 隐私合规 =====
        "是否符合GDPR/CCPA要求？": {
            "explanation_zh": "这个问题评估是否符合GDPR、CCPA等数据隐私法规的要求。",
            "category": "general",
            "hints_zh": []
        },
        "是否获得用户数据使用同意？": {
            "explanation_zh": "这个问题评估是否在使用用户数据前获得明确同意，满足隐私法规要求。",
            "category": "general",
            "hints_zh": []
        },
        "是否实施数据最小化原则？": {
            "explanation_zh": "这个问题评估是否只收集和使用完成任务所需的最少数据。",
            "category": "data_protection",
            "hints_zh": []
        },
        "是否有数据删除机制？": {
            "explanation_zh": "这个问题评估是否能应用户要求删除其个人数据，满足被遗忘权要求。",
            "category": "data_protection",
            "hints_zh": []
        },
        "是否涉及跨境数据传输？": {
            "explanation_zh": "这个问题评估是否将数据传输到其他国家或地区，可能面临数据本地化要求。",
            "category": "general",
            "hints_zh": []
        },
        "是否符合数据本地化要求？": {
            "explanation_zh": "这个问题评估是否符合特定司法管辖区的数据本地化要求。",
            "category": "general",
            "hints_zh": []
        },
        "是否有数据传输协议？": {
            "explanation_zh": "这个问题评估跨境数据传输是否有合法的数据传输协议（如标准合同条款）。",
            "category": "general",
            "hints_zh": []
        },
        "是否了解适用的AI法规？": {
            "explanation_zh": "这个问题评估是否了解适用于您AI系统的法规和标准（如EU AI Act）。",
            "category": "general",
            "hints_zh": []
        },
        "是否有合规检查流程？": {
            "explanation_zh": "这个问题评估是否有定期的合规检查流程，确保持续符合法规要求。",
            "category": "general",
            "hints_zh": []
        },
        "是否记录AI决策过程？": {
            "explanation_zh": "这个问题评估是否记录AI的决策过程，满足可解释性和审计要求。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否有人工审核机制？": {
            "explanation_zh": "这个问题评估关键AI决策是否有人工审核，确保决策合理性。",
            "category": "access_control",
            "hints_zh": []
        },

        # ===== Extended Risks: BCP01-02 业务连续性 =====
        "是否有灾难恢复计划？": {
            "explanation_zh": "这个问题评估是否有灾难恢复计划，在AI系统故障时能快速恢复业务。",
            "category": "general",
            "hints_zh": []
        },
        "是否有备份模型？": {
            "explanation_zh": "这个问题评估是否有备份模型，在主模型故障时可以切换使用。",
            "category": "general",
            "hints_zh": []
        },
        "是否测试过故障切换？": {
            "explanation_zh": "这个问题评估是否测试过故障切换流程，验证备份方案的有效性。",
            "category": "testing",
            "hints_zh": []
        },
        "RTO和RPO是否明确？": {
            "explanation_zh": "这个问题评估是否明确定义了恢复时间目标(RTO)和恢复点目标(RPO)。",
            "category": "general",
            "hints_zh": []
        },
        "是否依赖单一供应商？": {
            "explanation_zh": "这个问题评估是否过度依赖单一AI供应商，存在供应商锁定风险。",
            "category": "general",
            "hints_zh": []
        },
        "是否有迁移计划？": {
            "explanation_zh": "这个问题评估是否有计划在需要时迁移到其他供应商或平台。",
            "category": "general",
            "hints_zh": []
        },
        "数据是否可导出？": {
            "explanation_zh": "这个问题评估是否能导出数据，便于迁移到其他平台。",
            "category": "general",
            "hints_zh": []
        },

        # ===== Extended Risks: ETHICS01-03 伦理偏见 =====
        "是否测试过模型偏见？": {
            "explanation_zh": "这个问题评估是否测试过模型在不同人群上的表现，检测算法偏见和歧视性结果。",
            "category": "testing",
            "hints_zh": [
                "请从以下方面思考：1) 测试维度 - 是否测试性别、种族、年龄、地域等维度的偏见？2) 测试方法 - 使用什么方法测试？对比不同群体的准确率、假阳性率？3) 测试数据 - 测试数据是否覆盖各个群体？4) 偏见指标 - 使用什么公平性指标？统计平等、机会平等、预测平等？5) 测试频率 - 多久测试一次？每次模型更新都测试吗？"
            ]
        },
        "训练数据是否代表性充分？": {
            "explanation_zh": "这个问题评估训练数据是否充分代表各个群体，避免因数据不平衡导致偏见。",
            "category": "data_protection",
            "hints_zh": []
        },
        "是否有公平性指标？": {
            "explanation_zh": "这个问题评估是否定义和监控公平性指标，量化模型的公平性。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否有偏见缓解措施？": {
            "explanation_zh": "这个问题评估是否有措施缓解检测到的偏见，如重新采样、重新加权、后处理调整。",
            "category": "general",
            "hints_zh": []
        },
        "AI决策是否可解释？": {
            "explanation_zh": "这个问题评估AI的决策过程是否可以向用户和利益相关者解释。",
            "category": "general",
            "hints_zh": []
        },
        "是否提供决策依据？": {
            "explanation_zh": "这个问题评估是否向用户提供AI决策的依据和理由。",
            "category": "general",
            "hints_zh": []
        },
        "用户是否知道在与AI交互？": {
            "explanation_zh": "这个问题评估是否明确告知用户他们正在与AI系统交互，而非人类。",
            "category": "general",
            "hints_zh": []
        },
        "是否明确AI系统责任人？": {
            "explanation_zh": "这个问题评估是否明确指定AI系统的责任人，在出现问题时能追责。",
            "category": "general",
            "hints_zh": []
        },
        "是否有事故响应流程？": {
            "explanation_zh": "这个问题评估是否有AI系统事故的响应流程，能快速处理问题。",
            "category": "general",
            "hints_zh": []
        },
        "是否有保险覆盖？": {
            "explanation_zh": "这个问题评估是否有保险覆盖AI系统可能造成的损失和责任。",
            "category": "general",
            "hints_zh": []
        },

        # ===== Extended Risks: SUPPLY01-02 供应链 =====
        "是否验证第三方模型来源？": {
            "explanation_zh": "这个问题评估是否验证第三方预训练模型的来源和可信度。",
            "category": "data_protection",
            "hints_zh": []
        },
        "是否测试模型安全性？": {
            "explanation_zh": "这个问题评估是否测试第三方模型的安全性，检测后门和漏洞。",
            "category": "testing",
            "hints_zh": []
        },
        "是否有模型审计？": {
            "explanation_zh": "这个问题评估是否对第三方模型进行安全审计，评估其风险。",
            "category": "testing",
            "hints_zh": []
        },
        "是否有API备份方案？": {
            "explanation_zh": "这个问题评估依赖外部AI API时是否有备份方案，防止API不可用。",
            "category": "general",
            "hints_zh": []
        },
        "是否监控API可用性？": {
            "explanation_zh": "这个问题评估是否监控外部AI API的可用性和性能。",
            "category": "monitoring",
            "hints_zh": []
        },
        "是否有SLA保障？": {
            "explanation_zh": "这个问题评估外部AI API是否有服务级别协议(SLA)保障可用性和性能。",
            "category": "general",
            "hints_zh": []
        },
    }

    @staticmethod
    def enhance_question(question: str, question_zh: str, language: str = 'zh') -> dict:
        """
        Enhance a question with explanation and hints.

        Returns:
            Dict with enhanced question information including:
            - question: The question text
            - explanation: What the question evaluates (问题说明)
            - hints: Detailed hints for complex questions (empty list for simple questions)
            - category: Question category for smart skip logic
        """
        # Try to find question-specific enhancement
        enhancement = QuestionEnhancer.QUESTION_SPECIFIC_ENHANCEMENTS.get(question)

        if not enhancement:
            # Fallback: no specific enhancement found
            return {
                'question': question_zh if language == 'zh' else question,
                'explanation': '这个问题有助于评估您的安全状况' if language == 'zh' else 'This question helps assess your security posture',
                'hints': [],
                'category': 'general'
            }

        if language == 'zh':
            return {
                'question': question_zh,
                'explanation': enhancement['explanation_zh'],
                'hints': enhancement.get('hints_zh', []),
                'category': enhancement['category']
            }
        else:
            # For English, we can add translations later if needed
            return {
                'question': question,
                'explanation': enhancement['explanation_zh'],  # Using Chinese for now
                'hints': enhancement.get('hints_zh', []),
                'category': enhancement['category']
            }

