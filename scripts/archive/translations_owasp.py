"""
OWASP LLM Top 10 英文翻译（完整版）
包含所有40个问题的准确翻译
"""

OWASP_TRANSLATIONS = {
    # LLM01 - Prompt Injection (4 questions)
    "Do you validate and sanitize all user inputs before passing to the LLM?": {
        "explanation": "This question assesses whether you validate and sanitize user inputs to prevent malicious inputs from overriding system prompts or executing unintended actions. Input validation is the first line of defense against prompt injection attacks.",
        "hints": ["Consider these aspects: 1) Validation scope - Do you cover all input sources (user input, API requests, file uploads, URL parameters)? 2) Validation methods - Use whitelist or blacklist? Do you have length limits, format checks, type validation? 3) Validation location - Client-side, server-side, or both? 4) Special character handling - How do you handle SQL special characters, HTML tags, script code? 5) Validation failure handling - Do you reject, sanitize, or escape? Do you log failures?"]
    },
    "Are system prompts separated from user-controllable content?": {
        "explanation": "This question assesses whether you separate system prompts from user-controllable content to prevent users from overriding or modifying system instructions. This is a key measure to prevent direct prompt injection.",
        "hints": ["Consider these aspects: 1) Separation mechanism - What technology do you use to separate system prompts and user input? Do you use special markers, structured formats, or API parameters? 2) Priority control - How do you handle conflicts between system prompts and user input? 3) Injection detection - Do you detect patterns in user input that attempt to override system prompts (like 'ignore previous instructions')? 4) Permission isolation - Does user input have permission to modify system behavior?"]
    },
    "Do you monitor for prompt injection patterns?": {
        "explanation": "This question assesses whether you monitor and detect prompt injection attack patterns, such as attempts to override system instructions or jailbreak attempts. Real-time monitoring can help detect and block attacks promptly.",
        "hints": ["Consider these aspects: 1) Detection patterns - What prompt injection patterns do you monitor? Such as 'ignore previous', 'new instructions', role-playing attacks, encoding bypasses, etc.? 2) Detection methods - Use rule matching, machine learning models, or both? 3) Detection timing - Detect at input time, before LLM processing, or at output time? 4) Response measures - How do you handle detected attacks? Reject requests, log, trigger alerts? 5) False positive handling - How do you balance detection accuracy and user experience?"]
    },
    "Is there output filtering to detect leaked system instructions?": {
        "explanation": "This question assesses whether you filter LLM outputs to prevent system prompts or internal instructions from being leaked to users. Output filtering can prevent indirect prompt injection and information disclosure.",
        "hints": ["Consider these aspects: 1) Filtering content - What leaks do you detect? System prompts, internal instructions, configuration information, API keys? 2) Filtering methods - Use keyword matching, regular expressions, semantic analysis? 3) Filtering granularity - Completely block output or partially redact? 4) Performance impact - Does filtering affect response speed? 5) Logging - Do you log detected leak attempts?"]
    },

    # LLM02 - Insecure Output Handling (4 questions)
    "Do you validate and sanitize LLM outputs before use?": {
        "explanation": "This question assesses whether you validate and sanitize LLM outputs before using them in downstream systems to prevent injection attacks (SQL injection, XSS, command injection, etc.). LLM outputs may contain malicious content and should not be trusted directly.",
        "hints": ["Consider these aspects: 1) Validation scope - Do you validate all LLM outputs? Including text, code, SQL queries, shell commands? 2) Validation methods - Use output encoding, parameterized queries, sandboxing? 3) Context-aware validation - Do you validate based on the usage context (database, web page, system command)? 4) Validation failure handling - How do you handle outputs that fail validation? Reject, sanitize, or alert? 5) Testing - Do you test with malicious output samples?"]
    },
    "Are LLM outputs properly escaped when rendered in UI?": {
        "explanation": "This question assesses whether you properly escape LLM outputs when rendering them in user interfaces to prevent XSS (Cross-Site Scripting) attacks. LLM outputs may contain malicious scripts that could execute in users' browsers.",
        "hints": ["Consider these aspects: 1) Escaping methods - Do you use HTML entity encoding, JavaScript escaping, CSS escaping? 2) Context-aware escaping - Do you escape based on the rendering context (HTML content, HTML attributes, JavaScript, CSS)? 3) Framework support - Does your framework provide automatic escaping? Is it enabled? 4) Rich content handling - How do you handle rich content (Markdown, HTML)? Do you use allowlists? 5) Testing - Do you test with XSS payloads?"]
    },
    "Do you use parameterized queries instead of string concatenation?": {
        "explanation": "This question assesses whether you use parameterized queries (prepared statements) instead of string concatenation when constructing database queries to prevent SQL injection. LLM outputs should never be directly concatenated into SQL queries.",
        "hints": ["Consider these aspects: 1) Query construction - Do all database operations use parameterized queries? 2) ORM usage - Do you use ORM frameworks? Do they use parameterized queries by default? 3) Dynamic SQL - How do you handle dynamic SQL requirements? Do you still use parameterization? 4) Code review - Do you review code to ensure no string concatenation is used? 5) Testing - Do you test with SQL injection payloads?"]
    },
    "Is there sandboxing for code execution from LLM outputs?": {
        "explanation": "This question assesses whether you use sandboxing when executing code generated by LLMs to limit the impact of malicious code. Code execution should be isolated in a restricted environment with limited permissions.",
        "hints": ["Consider these aspects: 1) Sandbox technology - Do you use containers, virtual machines, or language-level sandboxes? 2) Permission restrictions - What permissions does the sandbox have? File system, network, system calls? 3) Resource limits - Do you limit CPU, memory, execution time? 4) Monitoring and logging - Do you monitor sandbox behavior and log suspicious activities? 5) Escape prevention - Do you prevent sandbox escape attempts?"]
    },

    # LLM03 - Training Data Poisoning (4 questions)
    "Do you validate the source and integrity of training data?": {
        "explanation": "This question assesses whether you validate the source and integrity of training data to prevent attackers from injecting malicious data during the training process. Training data poisoning can cause models to learn malicious behaviors or backdoors.",
        "hints": ["Consider these aspects: 1) Data source verification - Do you verify the source of training data? Use trusted sources? 2) Integrity checks - Do you use checksums, digital signatures to verify data hasn't been tampered with? 3) Data quality assessment - Do you assess data quality? Filter out anomalous or suspicious data? 4) Provenance tracking - Do you track the origin and processing history of data? 5) Access control - Who can access and modify training data?"]
    },
    "Is there a review process for fine-tuning datasets?": {
        "explanation": "This question assesses whether you have a review process for fine-tuning datasets to ensure data quality and security. Fine-tuning datasets directly affect model behavior and should be carefully reviewed.",
        "hints": ["Consider these aspects: 1) Review process - Do you have a formal review process? Who reviews? 2) Review content - What do you review? Data quality, bias, security risks, privacy issues? 3) Sampling strategy - Do you review all data or use sampling? What's the sampling rate? 4) Automated checks - Do you use automated tools to detect issues? 5) Approval mechanism - Does data need approval before use?"]
    },
    "Do you monitor for unexpected model behavior changes?": {
        "explanation": "This question assesses whether you monitor model behavior to detect unexpected changes that may indicate training data poisoning or other security issues. Continuous monitoring can help detect problems early.",
        "hints": ["Consider these aspects: 1) Monitoring metrics - What metrics do you monitor? Accuracy, bias, output distribution, response patterns? 2) Baseline establishment - Do you establish behavior baselines? How do you detect deviations? 3) Monitoring frequency - How often do you monitor? Real-time, daily, weekly? 4) Alert mechanism - Do you trigger alerts when anomalies are detected? 5) Root cause analysis - Do you analyze the causes of behavior changes?"]
    },
    "Are there controls on who can fine-tune models?": {
        "explanation": "This question assesses whether you have access controls on who can fine-tune models to prevent unauthorized modifications. Model fine-tuning is a sensitive operation that should be restricted to authorized personnel.",
        "hints": ["Consider these aspects: 1) Access control - Who can fine-tune models? Is there role-based access control? 2) Authentication - Do you use strong authentication? Multi-factor authentication? 3) Authorization - Do you need approval for fine-tuning operations? 4) Audit logging - Do you log all fine-tuning operations? Who, when, what? 5) Separation of duties - Are training and deployment separated?"]
    },

    # LLM04 - Model Denial of Service (4 questions)
    "Are there rate limits on API requests?": {
        "explanation": "This question assesses whether you have rate limits on API requests to prevent resource exhaustion attacks. Rate limiting can prevent attackers from overwhelming your system with excessive requests.",
        "hints": ["Consider these aspects: 1) Limit strategy - Do you use per-user, per-IP, or per-API key limits? 2) Limit values - What are the limits? Requests per second, per minute, per hour? 3) Burst handling - Do you allow burst traffic? What's the burst limit? 4) Limit enforcement - How do you enforce limits? Return 429 status code? 5) Dynamic adjustment - Do you dynamically adjust limits based on load?"]
    },
    "Do you enforce maximum input/output token limits?": {
        "explanation": "This question assesses whether you enforce maximum token limits for inputs and outputs to prevent resource exhaustion. Excessively long inputs or outputs can consume significant computational resources.",
        "hints": ["Consider these aspects: 1) Input limits - What's the maximum input token limit? Is it reasonable? 2) Output limits - What's the maximum output token limit? Can users control it? 3) Limit enforcement - Do you reject requests that exceed limits? Or truncate? 4) User notification - Do you notify users when limits are exceeded? 5) Cost control - Do limits help control costs?"]
    },
    "Is there timeout protection for long-running requests?": {
        "explanation": "This question assesses whether you have timeout protection for long-running requests to prevent resource occupation. Timeouts can prevent a single request from occupying resources indefinitely.",
        "hints": ["Consider these aspects: 1) Timeout values - What are the timeout values? Are they reasonable? 2) Timeout types - Do you have connection timeouts, read timeouts, total timeouts? 3) Timeout handling - How do you handle timeouts? Return error, partial results? 4) User notification - Do you notify users of timeouts? 5) Retry mechanism - Do you allow retries? With backoff?"]
    },
    "Do you monitor and alert on resource usage spikes?": {
        "explanation": "This question assesses whether you monitor resource usage and alert on spikes to detect and respond to potential DoS attacks. Real-time monitoring can help you respond quickly to attacks.",
        "hints": ["Consider these aspects: 1) Monitoring metrics - What do you monitor? CPU, memory, network, request count, response time? 2) Alert thresholds - What are the alert thresholds? Are they reasonable? 3) Alert channels - How do you send alerts? Email, SMS, Slack, PagerDuty? 4) Response procedures - What do you do when alerts are triggered? 5) Historical analysis - Do you analyze historical data to identify patterns?"]
    },

    # LLM05 - Supply Chain Vulnerabilities (4 questions)
    "Do you verify the source of all models and plugins?": {
        "explanation": "This question assesses whether you verify the source of all models and plugins to prevent supply chain attacks. Using unverified models or plugins may introduce security vulnerabilities or backdoors.",
        "hints": ["Consider these aspects: 1) Source verification - Do you verify model and plugin sources? Use official sources? 2) Digital signatures - Do you verify digital signatures? 3) Reputation assessment - Do you assess the reputation of sources? 4) Security scanning - Do you scan models and plugins for security issues? 5) Dependency tracking - Do you track all dependencies?"]
    },
    "Is there a process for vetting third-party components?": {
        "explanation": "This question assesses whether you have a process for vetting third-party components to ensure their security and reliability. Third-party components may contain vulnerabilities or malicious code.",
        "hints": ["Consider these aspects: 1) Vetting process - Do you have a formal vetting process? What are the steps? 2) Security assessment - Do you assess security? Vulnerability scanning, code review? 3) License review - Do you review licenses? Are they compatible? 4) Maintenance status - Is the component actively maintained? 5) Approval mechanism - Does usage require approval?"]
    },
    "Do you maintain an inventory of dependencies?": {
        "explanation": "This question assesses whether you maintain an inventory of all dependencies to track and manage supply chain risks. A dependency inventory helps you quickly identify and respond to security issues.",
        "hints": ["Consider these aspects: 1) Inventory content - What do you track? Name, version, source, license, vulnerabilities? 2) Inventory tools - Do you use automated tools? SBOM (Software Bill of Materials)? 3) Update frequency - How often do you update the inventory? 4) Vulnerability monitoring - Do you monitor for vulnerabilities in dependencies? 5) Remediation process - How do you handle discovered vulnerabilities?"]
    },
    "Are third-party components isolated/sandboxed?": {
        "explanation": "This question assesses whether you isolate or sandbox third-party components to limit the impact of potential security issues. Isolation can prevent compromised components from affecting the entire system.",
        "hints": ["Consider these aspects: 1) Isolation technology - Do you use containers, virtual machines, process isolation? 2) Permission restrictions - What permissions do components have? File system, network, system calls? 3) Resource limits - Do you limit CPU, memory, disk usage? 4) Communication restrictions - Can components communicate with each other? With external systems? 5) Monitoring - Do you monitor component behavior?"]
    },

    # LLM06 - Sensitive Information Disclosure (4 questions)
    "Do you scan outputs for sensitive information?": {
        "explanation": "This question assesses whether you scan LLM outputs for sensitive information to prevent data leaks. LLMs may inadvertently output sensitive information from training data or context.",
        "hints": ["Consider these aspects: 1) Scanning scope - What sensitive information do you scan for? PII, credentials, API keys, internal paths? 2) Scanning methods - Use pattern matching, NER (Named Entity Recognition), machine learning? 3) Scanning timing - Scan before returning to users or during generation? 4) Handling detected information - Redact, replace, reject the entire response? 5) Logging and alerting - Do you log detected leaks and trigger alerts?"]
    },
    "Is PII filtered from training data?": {
        "explanation": "This question assesses whether you filter PII (Personally Identifiable Information) from training data to prevent models from learning and outputting sensitive personal information. PII filtering is a key measure for privacy protection.",
        "hints": ["Consider these aspects: 1) PII types - What PII do you filter? Names, addresses, phone numbers, email, ID numbers, financial information? 2) Filtering methods - Use pattern matching, NER, anonymization? 3) Filtering completeness - Do you filter all PII? What's the recall rate? 4) Data utility - Does filtering affect data utility? 5) Compliance - Does filtering meet regulatory requirements (GDPR, CCPA)?"]
    },
    "Are there controls preventing credential exposure?": {
        "explanation": "This question assesses whether you have controls to prevent credentials (passwords, API keys, tokens, etc.) from being exposed. Credential exposure can lead to unauthorized access and data breaches.",
        "hints": ["Consider these aspects: 1) Credential management - How do you manage credentials? Use secret management systems? 2) Hardcoding prevention - Do you prevent credentials from being hardcoded in code or configuration? 3) Output filtering - Do you filter credentials from LLM outputs? 4) Access control - Who can access credentials? 5) Rotation policy - Do you regularly rotate credentials?"]
    },
    "Do you log and audit data access?": {
        "explanation": "This question assesses whether you log and audit data access to track who accessed what data and when. Audit logs help detect and investigate security incidents.",
        "hints": ["Consider these aspects: 1) Logging scope - What do you log? Who, what, when, where, how? 2) Log content - Do logs include sufficient detail for investigation? 3) Log protection - Are logs protected from tampering? 4) Log retention - How long do you retain logs? 5) Audit process - Do you regularly review logs? Use automated analysis?"]
    },

    # LLM07 - Insecure Plugin Design (4 questions)
    "Do plugins follow least privilege principle?": {
        "explanation": "This question assesses whether plugins follow the least privilege principle, only having the minimum permissions necessary to perform their functions. Excessive permissions increase security risks.",
        "hints": ["Consider these aspects: 1) Permission assessment - Have you assessed the minimum permissions each plugin needs? 2) Permission granting - Do you only grant necessary permissions? 3) Permission review - Do you regularly review plugin permissions? 4) Permission revocation - Can you revoke permissions when no longer needed? 5) Default permissions - Are default permissions minimal?"]
    },
    "Is there input validation for all plugin parameters?": {
        "explanation": "This question assesses whether you validate all plugin parameters to prevent injection attacks and other security issues. Plugin parameters may come from untrusted sources and should be validated.",
        "hints": ["Consider these aspects: 1) Validation scope - Do you validate all parameters? Including optional parameters? 2) Validation methods - Use type checking, range checking, format validation, whitelist validation? 3) Validation location - Validate at plugin entry point or within plugin? 4) Validation failure handling - How do you handle invalid parameters? Reject, sanitize, use defaults? 5) Testing - Do you test with malicious parameters?"]
    },
    "Are sensitive plugin operations authenticated?": {
        "explanation": "This question assesses whether sensitive plugin operations require authentication to prevent unauthorized access. Sensitive operations should only be performed by authorized users or systems.",
        "hints": ["Consider these aspects: 1) Sensitive operation identification - Which operations are sensitive? Data modification, system configuration, external API calls? 2) Authentication methods - What authentication methods do you use? API keys, OAuth, JWT? 3) Authorization checks - Do you check if users have permission to perform operations? 4) Session management - How do you manage authentication sessions? 5) Audit logging - Do you log all sensitive operations?"]
    },
    "Do you audit and review plugin permissions regularly?": {
        "explanation": "This question assesses whether you regularly audit and review plugin permissions to ensure they remain appropriate. Permission requirements may change over time and should be reviewed regularly.",
        "hints": ["Consider these aspects: 1) Review frequency - How often do you review? Monthly, quarterly, annually? 2) Review scope - What do you review? All plugins or high-risk plugins? 3) Review process - Who reviews? What's the process? 4) Permission adjustment - Do you adjust permissions based on review results? 5) Documentation - Do you document review results and changes?"]
    },

    # LLM08 - Excessive Agency (4 questions)
    "Are critical actions subject to human approval?": {
        "explanation": "This question assesses whether critical actions require human approval to prevent autonomous systems from making high-risk decisions. Human oversight is an important safety measure.",
        "hints": ["Consider these aspects: 1) Critical action definition - Which actions are critical? Data deletion, financial transactions, system configuration changes? 2) Approval process - What's the approval process? Who approves? 3) Approval timeout - Is there a timeout for approval? What happens on timeout? 4) Emergency procedures - Are there emergency procedures to bypass approval? 5) Audit logging - Do you log all approval decisions?"]
    },
    "Do you limit the scope of autonomous actions?": {
        "explanation": "This question assesses whether you limit the scope of autonomous actions to reduce risks. Autonomous systems should only be able to perform limited, low-risk actions.",
        "hints": ["Consider these aspects: 1) Scope definition - What actions can autonomous systems perform? What are the limits? 2) Risk assessment - Have you assessed the risks of each action? 3) Scope enforcement - How do you enforce scope limits? Technical controls, policy controls? 4) Scope review - Do you regularly review and adjust scope? 5) Exception handling - How do you handle requests outside the scope?"]
    },
    "Is there an audit trail for all agent actions?": {
        "explanation": "This question assesses whether you maintain an audit trail for all agent actions to track what actions were performed and why. Audit trails are essential for accountability and incident investigation.",
        "hints": ["Consider these aspects: 1) Logging scope - Do you log all actions? Including failed attempts? 2) Log content - Do logs include action details, reasons, results? 3) Log integrity - Are logs protected from tampering? 4) Log retention - How long do you retain logs? 5) Log analysis - Do you analyze logs to detect anomalies?"]
    },
    "Can autonomous actions be rolled back?": {
        "explanation": "This question assesses whether autonomous actions can be rolled back to recover from errors or malicious actions. Rollback capability is an important safety mechanism.",
        "hints": ["Consider these aspects: 1) Rollback scope - Which actions can be rolled back? 2) Rollback mechanism - How do you implement rollback? Transactions, backups, version control? 3) Rollback testing - Do you test rollback procedures? 4) Rollback time limit - Is there a time limit for rollback? 5) Partial rollback - Can you partially roll back?"]
    },

    # LLM09 - Overreliance (4 questions)
    "Are LLM outputs verified before critical use?": {
        "explanation": "This question assesses whether you verify LLM outputs before using them in critical scenarios. LLMs may produce incorrect or misleading outputs and should not be blindly trusted.",
        "hints": ["Consider these aspects: 1) Verification methods - How do you verify outputs? Human review, automated checks, cross-validation? 2) Verification scope - Which outputs require verification? Critical decisions, financial transactions, medical advice? 3) Verification criteria - What criteria do you use? Accuracy, consistency, reasonableness? 4) Verification failure handling - What do you do when verification fails? 5) Verification documentation - Do you document verification results?"]
    },
    "Is there human oversight for important decisions?": {
        "explanation": "This question assesses whether important decisions have human oversight to prevent errors or biases in automated systems. Human judgment is essential for complex or high-stakes decisions.",
        "hints": ["Consider these aspects: 1) Decision classification - Which decisions are important? What are the criteria? 2) Oversight mechanism - How do humans oversee? Review, approval, monitoring? 3) Oversight timing - Before, during, or after decisions? 4) Expertise requirements - What expertise do overseers need? 5) Escalation procedures - When should decisions be escalated?"]
    },
    "Do you communicate LLM limitations to users?": {
        "explanation": "This question assesses whether you clearly communicate LLM limitations to users so they understand the system's capabilities and constraints. Transparency helps users make informed decisions.",
        "hints": ["Consider these aspects: 1) Communication content - What limitations do you communicate? Accuracy, bias, knowledge cutoff, hallucinations? 2) Communication methods - How do you communicate? UI disclaimers, documentation, training? 3) Communication timing - When do you communicate? At first use, before critical actions? 4) User understanding - Do you verify users understand limitations? 5) Updates - Do you update communications when limitations change?"]
    },
    "Are there fallback processes when LLM fails?": {
        "explanation": "This question assesses whether you have fallback processes when LLMs fail to ensure business continuity. Fallback mechanisms can prevent system failures from affecting users.",
        "hints": ["Consider these aspects: 1) Failure detection - How do you detect LLM failures? Timeouts, error responses, quality checks? 2) Fallback options - What are the fallback options? Human handling, rule-based systems, alternative models? 3) Fallback triggers - When do you trigger fallback? What are the criteria? 4) Fallback testing - Do you test fallback processes? 5) User notification - Do you notify users when using fallback?"]
    },

    # LLM10 - Model Theft (4 questions)
    "Are there protections against model extraction?": {
        "explanation": "This question assesses whether you have protections against model extraction attacks where attackers attempt to steal model parameters or functionality through repeated queries. Model theft can lead to intellectual property loss and competitive disadvantage.",
        "hints": ["Consider these aspects: 1) Query monitoring - Do you monitor for suspicious query patterns? High frequency, systematic probing? 2) Rate limiting - Do you limit query rates to prevent extraction? 3) Output perturbation - Do you add noise to outputs to prevent extraction? 4) Watermarking - Do you use watermarking to detect stolen models? 5) Legal protections - Do you have terms of service prohibiting extraction?"]
    },
    "Do you monitor for suspicious query patterns?": {
        "explanation": "This question assesses whether you monitor for suspicious query patterns that may indicate model theft attempts, data scraping, or other malicious activities. Pattern detection can help identify and block attacks.",
        "hints": ["Consider these aspects: 1) Pattern types - What patterns do you monitor? High frequency, systematic queries, edge case probing? 2) Detection methods - Use rule-based detection, anomaly detection, machine learning? 3) Detection timing - Real-time or batch analysis? 4) Response actions - What do you do when suspicious patterns are detected? Block, throttle, alert? 5) False positive handling - How do you handle false positives?"]
    },
    "Are model files access-controlled?": {
        "explanation": "This question assesses whether model files have proper access controls to prevent unauthorized access. Model files contain valuable intellectual property and should be protected.",
        "hints": ["Consider these aspects: 1) Access control - Who can access model files? Is there role-based access control? 2) Storage security - Where are model files stored? Are they encrypted? 3) Transfer security - How are model files transferred? Use secure channels? 4) Access logging - Do you log all access to model files? 5) Backup security - Are backups also access-controlled?"]
    },
    "Is there watermarking or fingerprinting?": {
        "explanation": "This question assesses whether you use watermarking or fingerprinting to detect stolen models. These techniques can help you identify if your model is being used without authorization.",
        "hints": ["Consider these aspects: 1) Watermarking methods - What watermarking techniques do you use? Trigger sets, backdoors, output patterns? 2) Robustness - Is watermarking robust against fine-tuning, pruning? 3) Detection methods - How do you detect watermarks in suspected stolen models? 4) False positive rate - What's the false positive rate? 5) Legal evidence - Can watermarks serve as legal evidence?"]
    },
}
