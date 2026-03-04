"""
AI Agent Top 10 英文翻译（完整版）
包含所有40个问题的准确翻译
"""

AGENT_TRANSLATIONS = {
    # AGENT01 - Tool/API Misuse (4 questions)
    "Do you validate all tool/API parameters before execution?": {
        "explanation": "This question assesses whether you validate all tool and API parameters before execution to prevent injection attacks and parameter manipulation. Unvalidated parameters may lead to unauthorized operations or system compromise.",
        "hints": ["Consider these aspects: 1) Parameter validation - Do you validate all parameters including optional ones? Type checking, range validation, format verification? 2) Validation methods - Use schema validation, whitelist validation, or custom validators? 3) Validation timing - Validate before passing to tools or within tools? 4) Error handling - How do you handle invalid parameters? Reject, sanitize, or use defaults? 5) Testing - Do you test with malicious parameter values?"]
    },
    "Are destructive operations protected by approval workflows?": {
        "explanation": "This question assesses whether destructive operations (data deletion, system configuration changes, etc.) require approval workflows to prevent accidental or malicious damage. Approval workflows are critical safety measures.",
        "hints": ["Consider these aspects: 1) Operation classification - Which operations are destructive? Data deletion, permission changes, resource termination? 2) Approval process - What's the approval workflow? Who approves? Multi-level approval? 3) Approval timeout - Is there a timeout? What happens on timeout? 4) Emergency procedures - Are there emergency bypass procedures? 5) Audit logging - Do you log all approval decisions and operations?"]
    },
    "Is there monitoring for unusual tool usage patterns?": {
        "explanation": "This question assesses whether you monitor for unusual tool usage patterns to detect potential attacks or misuse. Anomaly detection can help identify security incidents early.",
        "hints": ["Consider these aspects: 1) Monitoring metrics - What do you monitor? Tool call frequency, parameter patterns, error rates, execution time? 2) Baseline establishment - Do you establish normal usage baselines? 3) Anomaly detection - What methods do you use? Statistical analysis, machine learning, rule-based? 4) Alert mechanism - Do you trigger alerts on anomalies? What's the threshold? 5) Response procedures - What do you do when anomalies are detected?"]
    },
    "Do you log all tool/API calls with context?": {
        "explanation": "This question assesses whether you log all tool and API calls with sufficient context for audit and investigation. Comprehensive logging is essential for security monitoring and incident response.",
        "hints": ["Consider these aspects: 1) Logging scope - Do you log all calls including failed attempts? 2) Log content - What context do you log? User, timestamp, parameters, results, errors? 3) Log protection - Are logs protected from tampering? 4) Log retention - How long do you retain logs? 5) Log analysis - Do you analyze logs for security insights?"]
    },

    # AGENT02 - Permission Escalation (4 questions)
    "Are agent permissions based on least privilege?": {
        "explanation": "This question assesses whether agent permissions follow the least privilege principle, only granting the minimum permissions necessary for their functions. Excessive permissions increase security risks.",
        "hints": ["Consider these aspects: 1) Permission assessment - Have you assessed minimum required permissions for each agent? 2) Permission granting - Do you only grant necessary permissions? 3) Permission review - Do you regularly review agent permissions? 4) Permission revocation - Can you revoke permissions when no longer needed? 5) Default permissions - Are default permissions minimal?"]
    },
    "Do you validate permission chains across tool calls?": {
        "explanation": "This question assesses whether you validate permission chains when agents make multiple tool calls to prevent privilege escalation through chaining. Permission validation should consider the entire call chain.",
        "hints": ["Consider these aspects: 1) Chain tracking - Do you track the entire tool call chain? 2) Permission aggregation - Do you check if combined permissions exceed limits? 3) Transitive permissions - Do you prevent unauthorized permission inheritance? 4) Chain limits - Do you limit chain depth or complexity? 5) Audit logging - Do you log permission chains?"]
    },
    "Is there monitoring for permission escalation attempts?": {
        "explanation": "This question assesses whether you monitor for permission escalation attempts where agents try to gain unauthorized privileges. Detection can help prevent security breaches.",
        "hints": ["Consider these aspects: 1) Detection patterns - What patterns indicate escalation attempts? Accessing restricted resources, calling privileged APIs, modifying permissions? 2) Detection methods - Use rule-based detection, anomaly detection, or both? 3) Detection timing - Real-time or batch analysis? 4) Response actions - What do you do when attempts are detected? Block, alert, investigate? 5) False positive handling - How do you minimize false positives?"]
    },
    "Are agent roles and permissions regularly audited?": {
        "explanation": "This question assesses whether you regularly audit agent roles and permissions to ensure they remain appropriate and secure. Regular audits help identify and remediate permission issues.",
        "hints": ["Consider these aspects: 1) Audit frequency - How often do you audit? Monthly, quarterly, annually? 2) Audit scope - Do you audit all agents or high-risk agents? 3) Audit process - Who conducts audits? What's the process? 4) Remediation - Do you remediate issues found during audits? 5) Documentation - Do you document audit results and changes?"]
    },

    # AGENT03 - Multi-Step Attack Chains (4 questions)
    "Do you monitor for suspicious action sequences?": {
        "explanation": "This question assesses whether you monitor for suspicious sequences of actions that may indicate multi-step attacks. Attack chains often involve multiple seemingly benign actions that are malicious when combined.",
        "hints": ["Consider these aspects: 1) Sequence patterns - What suspicious sequences do you monitor? Data exfiltration patterns, privilege escalation chains, reconnaissance sequences? 2) Detection methods - Use sequence analysis, graph analysis, or machine learning? 3) Detection window - What time window do you consider for sequences? 4) Alert mechanism - Do you trigger alerts on suspicious sequences? 5) Investigation - Do you investigate detected sequences?"]
    },
    "Is there behavioral analysis across sessions?": {
        "explanation": "This question assesses whether you perform behavioral analysis across multiple sessions to detect long-term attack patterns. Some attacks span multiple sessions and can only be detected through cross-session analysis.",
        "hints": ["Consider these aspects: 1) Session tracking - Do you track agent behavior across sessions? 2) Behavioral baselines - Do you establish normal behavior baselines? 3) Anomaly detection - Do you detect deviations from normal behavior? 4) Temporal analysis - Do you analyze behavior over time? 5) User correlation - Do you correlate behavior with user accounts?"]
    },
    "Can you detect gradual privilege accumulation?": {
        "explanation": "This question assesses whether you can detect gradual privilege accumulation where attackers slowly gain permissions over time. This is a common technique to avoid detection.",
        "hints": ["Consider these aspects: 1) Permission tracking - Do you track permission changes over time? 2) Accumulation detection - Do you detect unusual permission growth patterns? 3) Threshold setting - What thresholds trigger alerts? 4) Historical analysis - Do you analyze historical permission data? 5) Alert mechanism - Do you alert on gradual accumulation?"]
    },
    "Are there circuit breakers for anomalous behavior?": {
        "explanation": "This question assesses whether you have circuit breakers that automatically stop agents exhibiting anomalous behavior. Circuit breakers can prevent attacks from causing significant damage.",
        "hints": ["Consider these aspects: 1) Trigger conditions - What conditions trigger circuit breakers? Error rates, resource usage, suspicious patterns? 2) Breaker actions - What happens when triggered? Stop agent, limit permissions, require approval? 3) Recovery procedures - How do you recover from circuit breaker activation? 4) False positive handling - How do you handle false positives? 5) Testing - Do you test circuit breakers?"]
    },

    # AGENT04 - Autonomous Decision Risks (4 questions)
    "Are critical decisions subject to human approval?": {
        "explanation": "This question assesses whether critical decisions made by autonomous agents require human approval. Human oversight is essential for high-stakes decisions.",
        "hints": ["Consider these aspects: 1) Decision classification - Which decisions are critical? Financial transactions, data deletion, system changes? 2) Approval process - What's the approval workflow? Who approves? 3) Approval timeout - Is there a timeout? What happens on timeout? 4) Emergency procedures - Are there emergency bypass procedures? 5) Audit logging - Do you log all approval decisions?"]
    },
    "Do you use confidence thresholds for autonomous actions?": {
        "explanation": "This question assesses whether you use confidence thresholds to determine when autonomous actions are appropriate. Low-confidence decisions should require human review.",
        "hints": ["Consider these aspects: 1) Confidence calculation - How do you calculate confidence? Model confidence, rule-based scoring? 2) Threshold setting - What are the thresholds? Different thresholds for different actions? 3) Low-confidence handling - What happens when confidence is low? Require approval, use fallback, reject? 4) Threshold tuning - Do you tune thresholds based on performance? 5) Transparency - Do you communicate confidence to users?"]
    },
    "Is there a dry-run mode for testing decisions?": {
        "explanation": "This question assesses whether you have a dry-run mode for testing autonomous decisions without executing them. Dry-run mode helps validate decision logic safely.",
        "hints": ["Consider these aspects: 1) Dry-run implementation - How do you implement dry-run? Simulation, logging without execution? 2) Dry-run scope - What can be tested in dry-run? All decisions or subset? 3) Result validation - How do you validate dry-run results? 4) Production transition - How do you transition from dry-run to production? 5) Continuous testing - Do you continuously test in dry-run mode?"]
    },
    "Are all autonomous decisions logged and auditable?": {
        "explanation": "This question assesses whether all autonomous decisions are logged with sufficient detail for audit and investigation. Comprehensive logging is essential for accountability.",
        "hints": ["Consider these aspects: 1) Logging scope - Do you log all decisions including rejected ones? 2) Log content - What do you log? Decision inputs, reasoning, outputs, confidence? 3) Log protection - Are logs protected from tampering? 4) Log retention - How long do you retain logs? 5) Audit process - Do you regularly audit decision logs?"]
    },

    # AGENT05 - Context Poisoning (4 questions)
    "Do you validate the integrity of agent context?": {
        "explanation": "This question assesses whether you validate the integrity of agent context to prevent context poisoning attacks. Compromised context can lead to incorrect or malicious agent behavior.",
        "hints": ["Consider these aspects: 1) Validation methods - How do you validate context? Checksums, signatures, schema validation? 2) Validation timing - When do you validate? On load, before use, periodically? 3) Validation scope - What do you validate? All context or critical parts? 4) Validation failure handling - What happens when validation fails? Reject, reset, alert? 5) Context sources - Do you validate context sources?"]
    },
    "Is there protection against context manipulation?": {
        "explanation": "This question assesses whether you have protections against context manipulation where attackers try to modify agent context. Protection mechanisms can prevent context poisoning.",
        "hints": ["Consider these aspects: 1) Access control - Who can modify context? Is there role-based access control? 2) Modification tracking - Do you track all context modifications? 3) Integrity protection - Do you use encryption, signatures, or immutable storage? 4) Rollback capability - Can you rollback to previous context states? 5) Monitoring - Do you monitor for suspicious context modifications?"]
    },
    "Can you detect anomalous context changes?": {
        "explanation": "This question assesses whether you can detect anomalous context changes that may indicate attacks. Anomaly detection can help identify context poisoning attempts.",
        "hints": ["Consider these aspects: 1) Change monitoring - Do you monitor all context changes? 2) Anomaly detection - What methods do you use? Statistical analysis, pattern matching, machine learning? 3) Detection criteria - What changes are considered anomalous? Unexpected fields, unusual values, rapid changes? 4) Alert mechanism - Do you trigger alerts on anomalies? 5) Investigation - Do you investigate detected anomalies?"]
    },
    "Are there mechanisms to reset compromised context?": {
        "explanation": "This question assesses whether you have mechanisms to reset compromised context to a known good state. Reset capability is essential for recovery from context poisoning.",
        "hints": ["Consider these aspects: 1) Reset triggers - When do you reset context? On detection, on schedule, on demand? 2) Reset methods - How do you reset? Restore from backup, reinitialize, rebuild? 3) Reset scope - Do you reset all context or selective parts? 4) Impact assessment - Do you assess the impact of compromised context? 5) Testing - Do you test reset procedures?"]
    },

    # AGENT06 - Data Exfiltration via Tools (4 questions)
    "Do you monitor data flows through agent tools?": {
        "explanation": "This question assesses whether you monitor data flows through agent tools to detect potential data exfiltration. Monitoring can help identify unauthorized data transfers.",
        "hints": ["Consider these aspects: 1) Monitoring scope - Do you monitor all data flows? Input, output, tool-to-tool? 2) Monitoring methods - Use network monitoring, API logging, data tagging? 3) Sensitive data detection - Do you detect sensitive data in flows? 4) Alert mechanism - Do you trigger alerts on suspicious flows? 5) Flow analysis - Do you analyze flow patterns?"]
    },
    "Is there DLP for agent-generated outputs?": {
        "explanation": "This question assesses whether you have Data Loss Prevention (DLP) for agent-generated outputs to prevent sensitive data leaks. DLP can detect and block unauthorized data transfers.",
        "hints": ["Consider these aspects: 1) DLP scope - What outputs do you monitor? All outputs or high-risk ones? 2) Detection methods - What do you detect? PII, credentials, proprietary data? 3) Detection techniques - Use pattern matching, machine learning, data classification? 4) Response actions - What do you do when sensitive data is detected? Block, redact, alert? 5) False positive handling - How do you minimize false positives?"]
    },
    "Are sensitive data access patterns monitored?": {
        "explanation": "This question assesses whether you monitor sensitive data access patterns to detect potential exfiltration attempts. Unusual access patterns may indicate data theft.",
        "hints": ["Consider these aspects: 1) Access tracking - Do you track all sensitive data access? 2) Pattern analysis - What patterns do you analyze? Access frequency, volume, timing, destinations? 3) Baseline establishment - Do you establish normal access patterns? 4) Anomaly detection - Do you detect deviations from normal patterns? 5) Alert mechanism - Do you trigger alerts on suspicious patterns?"]
    },
    "Do you classify and tag sensitive data?": {
        "explanation": "This question assesses whether you classify and tag sensitive data to enable proper protection and monitoring. Data classification is fundamental for data security.",
        "hints": ["Consider these aspects: 1) Classification scheme - What classification levels do you use? Public, internal, confidential, restricted? 2) Classification methods - Use automated classification, manual tagging, or both? 3) Tagging implementation - How do you tag data? Metadata, labels, encryption? 4) Classification enforcement - Do you enforce access controls based on classification? 5) Classification review - Do you regularly review classifications?"]
    },

    # AGENT07 - Goal Misalignment (4 questions)
    "Are agent goals clearly defined and measurable?": {
        "explanation": "This question assesses whether agent goals are clearly defined and measurable to prevent goal misalignment. Clear goals help ensure agents behave as intended.",
        "hints": ["Consider these aspects: 1) Goal definition - Are goals specific, measurable, achievable, relevant, time-bound? 2) Goal documentation - Are goals documented and communicated? 3) Success metrics - How do you measure goal achievement? 4) Goal conflicts - Do you identify and resolve conflicting goals? 5) Goal review - Do you regularly review and update goals?"]
    },
    "Do you monitor for goal drift or misalignment?": {
        "explanation": "This question assesses whether you monitor for goal drift where agent behavior deviates from intended goals. Monitoring can help detect and correct misalignment early.",
        "hints": ["Consider these aspects: 1) Monitoring metrics - What metrics indicate goal drift? Behavior changes, outcome deviations, user feedback? 2) Baseline establishment - Do you establish expected behavior baselines? 3) Drift detection - How do you detect drift? Statistical analysis, comparison with goals? 4) Alert mechanism - Do you trigger alerts on drift? 5) Correction procedures - How do you correct drift?"]
    },
    "Are there guardrails to prevent harmful shortcuts?": {
        "explanation": "This question assesses whether you have guardrails to prevent agents from taking harmful shortcuts to achieve goals. Agents may find unintended ways to optimize for goals.",
        "hints": ["Consider these aspects: 1) Guardrail types - What guardrails do you have? Constraint rules, safety checks, prohibited actions? 2) Guardrail enforcement - How do you enforce guardrails? Pre-action checks, post-action validation? 3) Shortcut detection - Do you detect when agents take shortcuts? 4) Guardrail testing - Do you test guardrails with adversarial scenarios? 5) Guardrail updates - Do you update guardrails based on observed behavior?"]
    },
    "Is there regular review of agent objectives?": {
        "explanation": "This question assesses whether you regularly review agent objectives to ensure they remain appropriate and aligned with organizational goals. Regular reviews help maintain alignment.",
        "hints": ["Consider these aspects: 1) Review frequency - How often do you review? Monthly, quarterly, annually? 2) Review scope - Do you review all objectives or high-impact ones? 3) Review process - Who reviews? What's the process? 4) Objective adjustment - Do you adjust objectives based on reviews? 5) Stakeholder involvement - Do you involve stakeholders in reviews?"]
    },

    # AGENT08 - Interaction Manipulation (4 questions)
    "Is the agent clearly identified as non-human?": {
        "explanation": "This question assesses whether agents are clearly identified as non-human to prevent deception. Users should know when they're interacting with AI systems.",
        "hints": ["Consider these aspects: 1) Identification methods - How do you identify agents? UI indicators, disclaimers, explicit statements? 2) Identification timing - When do you identify? At start, throughout interaction? 3) Identification clarity - Is identification clear and unambiguous? 4) Regulatory compliance - Does identification meet regulatory requirements? 5) User understanding - Do you verify users understand they're interacting with AI?"]
    },
    "Are there limits on persuasive interactions?": {
        "explanation": "This question assesses whether you limit persuasive interactions to prevent manipulation. Agents should not use manipulative techniques to influence users.",
        "hints": ["Consider these aspects: 1) Persuasion detection - Do you detect persuasive language or techniques? 2) Persuasion limits - What limits do you impose? Prohibited techniques, frequency limits? 3) Context consideration - Do limits vary by context? Sales vs support? 4) Monitoring - Do you monitor for manipulative behavior? 5) User protection - Do you protect vulnerable users?"]
    },
    "Do you monitor for manipulation attempts?": {
        "explanation": "This question assesses whether you monitor for manipulation attempts where agents try to unduly influence users. Monitoring can help detect and prevent manipulation.",
        "hints": ["Consider these aspects: 1) Manipulation patterns - What patterns indicate manipulation? Emotional appeals, false urgency, deceptive framing? 2) Detection methods - Use natural language analysis, behavior analysis, user feedback? 3) Detection timing - Real-time or post-interaction analysis? 4) Response actions - What do you do when manipulation is detected? 5) User notification - Do you notify users of manipulation attempts?"]
    },
    "Are users educated about agent capabilities?": {
        "explanation": "This question assesses whether you educate users about agent capabilities and limitations so they can make informed decisions. User education helps prevent overreliance and misuse.",
        "hints": ["Consider these aspects: 1) Education content - What do you educate about? Capabilities, limitations, appropriate use cases? 2) Education methods - How do you educate? Documentation, tutorials, in-app guidance? 3) Education timing - When do you educate? Onboarding, first use, ongoing? 4) Understanding verification - Do you verify users understand? 5) Education updates - Do you update education as capabilities change?"]
    },

    # AGENT09 - Resource Exhaustion (4 questions)
    "Are there resource limits for agent operations?": {
        "explanation": "This question assesses whether you have resource limits for agent operations to prevent resource exhaustion. Limits can prevent agents from consuming excessive resources.",
        "hints": ["Consider these aspects: 1) Resource types - What resources do you limit? CPU, memory, network, API calls, execution time? 2) Limit values - What are the limits? Are they reasonable? 3) Limit enforcement - How do you enforce limits? Hard limits, soft limits with alerts? 4) Limit exceptions - Are there exceptions for special cases? 5) Limit tuning - Do you tune limits based on usage patterns?"]
    },
    "Do you monitor and alert on resource usage?": {
        "explanation": "This question assesses whether you monitor resource usage and alert on excessive consumption. Monitoring can help detect resource exhaustion attacks or inefficient agents.",
        "hints": ["Consider these aspects: 1) Monitoring metrics - What do you monitor? CPU, memory, network, API calls, costs? 2) Alert thresholds - What thresholds trigger alerts? 3) Alert channels - How do you send alerts? Email, SMS, dashboards? 4) Alert response - What do you do when alerts are triggered? 5) Historical analysis - Do you analyze historical resource usage?"]
    },
    "Are there circuit breakers for runaway agents?": {
        "explanation": "This question assesses whether you have circuit breakers that automatically stop runaway agents consuming excessive resources. Circuit breakers can prevent resource exhaustion.",
        "hints": ["Consider these aspects: 1) Trigger conditions - What conditions trigger circuit breakers? Resource thresholds, error rates, execution time? 2) Breaker actions - What happens when triggered? Stop agent, throttle, require approval? 3) Recovery procedures - How do you recover from circuit breaker activation? 4) Testing - Do you test circuit breakers? 5) False positive handling - How do you minimize false positives?"]
    },
    "Is there cost tracking and budgeting?": {
        "explanation": "This question assesses whether you track costs and have budgets for agent operations. Cost control is important for managing AI system expenses.",
        "hints": ["Consider these aspects: 1) Cost tracking - What costs do you track? API calls, compute, storage, third-party services? 2) Budget setting - Do you set budgets? Per agent, per user, per project? 3) Budget enforcement - How do you enforce budgets? Hard limits, alerts, approval requirements? 4) Cost optimization - Do you optimize costs? 5) Cost reporting - Do you provide cost reports?"]
    },

    # AGENT10 - Inadequate Monitoring (4 questions)
    "Do you log all agent actions and decisions?": {
        "explanation": "This question assesses whether you log all agent actions and decisions for audit and investigation. Comprehensive logging is essential for monitoring and accountability.",
        "hints": ["Consider these aspects: 1) Logging scope - Do you log all actions including failed attempts? 2) Log content - What do you log? Actions, decisions, reasoning, inputs, outputs? 3) Log protection - Are logs protected from tampering? 4) Log retention - How long do you retain logs? 5) Log analysis - Do you analyze logs for insights?"]
    },
    "Is there real-time monitoring of agent behavior?": {
        "explanation": "This question assesses whether you have real-time monitoring of agent behavior to detect issues promptly. Real-time monitoring enables quick response to problems.",
        "hints": ["Consider these aspects: 1) Monitoring metrics - What do you monitor in real-time? Actions, errors, performance, resource usage? 2) Monitoring tools - What tools do you use? Dashboards, alerting systems? 3) Alert mechanism - Do you trigger real-time alerts? 4) Response procedures - What do you do when issues are detected? 5) Monitoring coverage - Do you monitor all agents or critical ones?"]
    },
    "Can you explain agent decision-making?": {
        "explanation": "This question assesses whether you can explain agent decision-making to provide transparency and enable debugging. Explainability is important for trust and accountability.",
        "hints": ["Consider these aspects: 1) Explanation methods - How do you explain decisions? Reasoning traces, feature importance, natural language explanations? 2) Explanation detail - What level of detail do you provide? High-level or detailed? 3) Explanation accessibility - Who can access explanations? Users, operators, auditors? 4) Explanation timing - When are explanations available? On demand, automatically logged? 5) Explanation accuracy - Are explanations faithful to actual decision process?"]
    },
    "Are audit trails maintained and reviewable?": {
        "explanation": "This question assesses whether you maintain audit trails and make them reviewable for compliance and investigation. Audit trails are essential for accountability.",
        "hints": ["Consider these aspects: 1) Audit trail content - What do you include? All actions, decisions, changes, access? 2) Trail protection - Are audit trails tamper-proof? 3) Trail retention - How long do you retain audit trails? 4) Review process - Who can review? What's the process? 5) Compliance - Do audit trails meet regulatory requirements?"]
    },
}
