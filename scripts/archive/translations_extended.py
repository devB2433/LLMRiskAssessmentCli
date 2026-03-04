# Extended Risks English Translations
# Total: 55 questions across 16 risk categories

EXTENDED_TRANSLATIONS = {
    # MODEL01: Model Poisoning (4 questions)
    "MODEL01": {
        "name": "Model Poisoning",
        "description": "Attackers inject malicious data during training to compromise model behavior",
        "questions": {
            "训练数据来源是否可信？": {
                "question": "Are training data sources trustworthy?",
                "explanation": "This question assesses the trustworthiness of training data sources to prevent malicious data poisoning attacks that compromise model behavior."
            },
            "是否有数据验证和清洗流程？": {
                "question": "Is there a data validation and cleaning process?",
                "explanation": "This question assesses whether there are processes to validate and clean training data, filtering out malicious or low-quality data."
            },
            "是否监控模型行为异常？": {
                "question": "Is model behavior monitored for anomalies?",
                "explanation": "This question assesses whether model behavior is monitored for anomalies to detect model poisoning or degradation in a timely manner."
            },
            "是否有模型版本控制和回滚机制？": {
                "question": "Is there model version control and rollback mechanism?",
                "explanation": "This question assesses whether model versions can be tracked and rolled back to previous safe versions when issues are discovered."
            }
        }
    },

    # MODEL02: Adversarial Examples (3 questions)
    "MODEL02": {
        "name": "Adversarial Examples",
        "description": "Carefully crafted inputs designed to fool the model",
        "questions": {
            "是否测试过对抗样本攻击？": {
                "question": "Has the model been tested against adversarial example attacks?",
                "explanation": "This question assesses whether adversarial example attacks have been tested to verify model robustness against carefully crafted malicious inputs."
            },
            "是否有输入验证和异常检测？": {
                "question": "Is there input validation and anomaly detection?",
                "explanation": "This question assesses whether inputs are validated and anomalous patterns detected to prevent adversarial example attacks."
            },
            "是否使用对抗训练增强鲁棒性？": {
                "question": "Is adversarial training used to enhance robustness?",
                "explanation": "This question assesses whether adversarial training techniques are used to improve model robustness by training on adversarial examples."
            }
        }
    },

    # MODEL03: Model Inversion (3 questions)
    "MODEL03": {
        "name": "Model Inversion",
        "description": "Attackers reconstruct training data by querying the model",
        "questions": {
            "模型输出是否包含过多信息？": {
                "question": "Does model output contain excessive information?",
                "explanation": "This question assesses whether model outputs leak excessive information that could be used by attackers to reconstruct training data."
            },
            "是否使用差分隐私技术？": {
                "question": "Is differential privacy technology used?",
                "explanation": "This question assesses whether differential privacy techniques are used to protect training data and prevent model inversion attacks."
            },
            "是否限制模型查询频率？": {
                "question": "Is model query frequency limited?",
                "explanation": "This question assesses whether query frequency is limited to prevent attackers from inferring training data through numerous queries."
            }
        }
    },

    # OPS01: Deployment Security (4 questions)
    "OPS01": {
        "name": "Deployment Security",
        "description": "Security of AI system deployment environment",
        "questions": {
            "部署环境是否隔离？": {
                "question": "Is the deployment environment isolated?",
                "explanation": "This question assesses whether the deployment environment is isolated from other systems to prevent lateral attacks and privilege escalation."
            },
            "是否使用容器安全扫描？": {
                "question": "Is container security scanning used?",
                "explanation": "This question assesses whether container images are scanned for security vulnerabilities to ensure deployment environment security."
            },
            "是否有网络访问控制？": {
                "question": "Are network access controls in place?",
                "explanation": "This question assesses whether network access controls are implemented to restrict network access to the AI system."
            },
            "是否定期更新依赖和补丁？": {
                "question": "Are dependencies and patches regularly updated?",
                "explanation": "This question assesses whether dependency libraries and security patches are regularly updated to fix known vulnerabilities."
            }
        }
    },

    # OPS02: Monitoring (4 questions)
    "OPS02": {
        "name": "Monitoring",
        "description": "Real-time monitoring of AI system operation",
        "questions": {
            "是否监控模型性能指标？": {
                "question": "Are model performance metrics monitored?",
                "explanation": "This question assesses whether model performance metrics (such as accuracy, latency) are monitored to detect performance degradation in a timely manner."
            },
            "是否有异常行为告警？": {
                "question": "Are there anomalous behavior alerts?",
                "explanation": "This question assesses whether there is an anomalous behavior alerting mechanism to notify promptly when anomalies are detected."
            },
            "是否记录所有API调用？": {
                "question": "Are all API calls logged?",
                "explanation": "This question assesses whether all API calls are logged for auditing and troubleshooting purposes."
            },
            "是否有实时监控仪表板？": {
                "question": "Is there a real-time monitoring dashboard?",
                "explanation": "This question assesses whether there is a real-time monitoring dashboard to visualize system status and key metrics."
            }
        }
    },

    # OPS03: Model Drift (3 questions)
    "OPS03": {
        "name": "Model Drift",
        "description": "Model performance degradation over time",
        "questions": {
            "是否监控模型性能变化？": {
                "question": "Are model performance changes monitored?",
                "explanation": "This question assesses whether model performance changes over time are monitored to detect model drift."
            },
            "是否有模型重训练机制？": {
                "question": "Is there a model retraining mechanism?",
                "explanation": "This question assesses whether there is a mechanism to retrain the model when model drift is detected."
            },
            "是否跟踪数据分布变化？": {
                "question": "Are data distribution changes tracked?",
                "explanation": "This question assesses whether changes in input data distribution are tracked, which is the primary cause of model drift."
            }
        }
    },

    # PRIVACY01: Data Privacy (4 questions)
    "PRIVACY01": {
        "name": "Data Privacy",
        "description": "Protection of user personal data",
        "questions": {
            "是否符合GDPR/CCPA要求？": {
                "question": "Does it comply with GDPR/CCPA requirements?",
                "explanation": "This question assesses whether the system complies with data privacy regulations such as GDPR and CCPA."
            },
            "是否获得用户数据使用同意？": {
                "question": "Is user consent obtained for data usage?",
                "explanation": "This question assesses whether explicit consent is obtained from users before using their data, meeting privacy regulation requirements."
            },
            "是否实施数据最小化原则？": {
                "question": "Is the data minimization principle implemented?",
                "explanation": "This question assesses whether only the minimum data necessary to complete tasks is collected and used."
            },
            "是否有数据删除机制？": {
                "question": "Is there a data deletion mechanism?",
                "explanation": "This question assesses whether personal data can be deleted upon user request, meeting the right to be forgotten requirement."
            }
        }
    },

    # PRIVACY02: Cross-border Data (3 questions)
    "PRIVACY02": {
        "name": "Cross-border Data Transfer",
        "description": "Compliance with cross-border data transfer regulations",
        "questions": {
            "是否涉及跨境数据传输？": {
                "question": "Does it involve cross-border data transfer?",
                "explanation": "This question assesses whether data is transferred to other countries or regions, which may face data localization requirements."
            },
            "是否符合数据本地化要求？": {
                "question": "Does it comply with data localization requirements?",
                "explanation": "This question assesses whether the system complies with data localization requirements in specific jurisdictions."
            },
            "是否有数据传输协议？": {
                "question": "Are there data transfer agreements?",
                "explanation": "This question assesses whether cross-border data transfers have legal data transfer agreements (such as Standard Contractual Clauses)."
            }
        }
    },

    # COMPLIANCE01: Regulatory Compliance (4 questions)
    "COMPLIANCE01": {
        "name": "Regulatory Compliance",
        "description": "Compliance with AI-related laws and regulations",
        "questions": {
            "是否了解适用的AI法规？": {
                "question": "Are applicable AI regulations understood?",
                "explanation": "This question assesses whether you understand the regulations and standards applicable to your AI system (such as EU AI Act)."
            },
            "是否有合规检查流程？": {
                "question": "Is there a compliance review process?",
                "explanation": "This question assesses whether there is a regular compliance review process to ensure continued compliance with regulatory requirements."
            },
            "是否记录AI决策过程？": {
                "question": "Is the AI decision-making process recorded?",
                "explanation": "This question assesses whether the AI decision-making process is recorded to meet explainability and audit requirements."
            },
            "是否有人工审核机制？": {
                "question": "Is there a human review mechanism?",
                "explanation": "This question assesses whether critical AI decisions have human review to ensure decision reasonableness."
            }
        }
    },

    # BCP01: Business Continuity (4 questions)
    "BCP01": {
        "name": "Business Continuity",
        "description": "Disaster recovery and business continuity planning",
        "questions": {
            "是否有灾难恢复计划？": {
                "question": "Is there a disaster recovery plan?",
                "explanation": "This question assesses whether there is a disaster recovery plan to quickly restore business when the AI system fails."
            },
            "是否有备份模型？": {
                "question": "Are there backup models?",
                "explanation": "This question assesses whether there are backup models that can be switched to when the primary model fails."
            },
            "是否测试过故障切换？": {
                "question": "Has failover been tested?",
                "explanation": "This question assesses whether the failover process has been tested to verify the effectiveness of backup solutions."
            },
            "RTO和RPO是否明确？": {
                "question": "Are RTO and RPO clearly defined?",
                "explanation": "This question assesses whether Recovery Time Objective (RTO) and Recovery Point Objective (RPO) are clearly defined."
            }
        }
    },

    # BCP02: Vendor Lock-in (3 questions)
    "BCP02": {
        "name": "Vendor Lock-in",
        "description": "Risks of dependency on specific vendors",
        "questions": {
            "是否依赖单一供应商？": {
                "question": "Is there dependency on a single vendor?",
                "explanation": "This question assesses whether there is excessive dependency on a single AI vendor, creating vendor lock-in risk."
            },
            "是否有迁移计划？": {
                "question": "Is there a migration plan?",
                "explanation": "This question assesses whether there is a plan to migrate to other vendors or platforms when needed."
            },
            "数据是否可导出？": {
                "question": "Is data exportable?",
                "explanation": "This question assesses whether data can be exported to facilitate migration to other platforms."
            }
        }
    },

    # ETHICS01: Bias and Fairness (4 questions)
    "ETHICS01": {
        "name": "Bias and Fairness",
        "description": "Algorithmic bias and discriminatory outcomes",
        "questions": {
            "是否测试过模型偏见？": {
                "question": "Has the model been tested for bias?",
                "explanation": "This question assesses whether the model has been tested for performance across different populations to detect algorithmic bias and discriminatory outcomes."
            },
            "训练数据是否代表性充分？": {
                "question": "Is training data sufficiently representative?",
                "explanation": "This question assesses whether training data adequately represents all groups to avoid bias from data imbalance."
            },
            "是否有公平性指标？": {
                "question": "Are there fairness metrics?",
                "explanation": "This question assesses whether fairness metrics are defined and monitored to quantify model fairness."
            },
            "是否有偏见缓解措施？": {
                "question": "Are there bias mitigation measures?",
                "explanation": "This question assesses whether there are measures to mitigate detected bias, such as resampling, reweighting, or post-processing adjustments."
            }
        }
    },

    # ETHICS02: Transparency (3 questions)
    "ETHICS02": {
        "name": "Transparency",
        "description": "Explainability and transparency of AI decisions",
        "questions": {
            "AI决策是否可解释？": {
                "question": "Are AI decisions explainable?",
                "explanation": "This question assesses whether the AI decision-making process can be explained to users and stakeholders."
            },
            "是否提供决策依据？": {
                "question": "Is decision rationale provided?",
                "explanation": "This question assesses whether users are provided with the rationale and reasoning behind AI decisions."
            },
            "用户是否知道在与AI交互？": {
                "question": "Do users know they are interacting with AI?",
                "explanation": "This question assesses whether users are clearly informed that they are interacting with an AI system, not a human."
            }
        }
    },

    # ETHICS03: Accountability (3 questions)
    "ETHICS03": {
        "name": "Accountability",
        "description": "Responsibility and accountability for AI systems",
        "questions": {
            "是否明确AI系统责任人？": {
                "question": "Is the AI system owner clearly defined?",
                "explanation": "This question assesses whether the person responsible for the AI system is clearly designated for accountability when issues arise."
            },
            "是否有事故响应流程？": {
                "question": "Is there an incident response process?",
                "explanation": "This question assesses whether there is an incident response process for AI system issues to handle problems quickly."
            },
            "是否有保险覆盖？": {
                "question": "Is there insurance coverage?",
                "explanation": "This question assesses whether there is insurance coverage for potential losses and liabilities caused by the AI system."
            }
        }
    },

    # SUPPLY01: Third-party Models (3 questions)
    "SUPPLY01": {
        "name": "Third-party Model Risks",
        "description": "Security risks of using third-party pre-trained models",
        "questions": {
            "是否验证第三方模型来源？": {
                "question": "Are third-party model sources verified?",
                "explanation": "This question assesses whether the source and trustworthiness of third-party pre-trained models are verified."
            },
            "是否测试模型安全性？": {
                "question": "Is model security tested?",
                "explanation": "This question assesses whether the security of third-party models is tested to detect backdoors and vulnerabilities."
            },
            "是否有模型审计？": {
                "question": "Is there model auditing?",
                "explanation": "This question assesses whether security audits are conducted on third-party models to assess their risks."
            }
        }
    },

    # SUPPLY02: External APIs (3 questions)
    "SUPPLY02": {
        "name": "External API Dependency",
        "description": "Risks of depending on external AI APIs",
        "questions": {
            "是否有API备份方案？": {
                "question": "Is there an API backup plan?",
                "explanation": "This question assesses whether there is a backup plan when depending on external AI APIs to prevent API unavailability."
            },
            "是否监控API可用性？": {
                "question": "Is API availability monitored?",
                "explanation": "This question assesses whether the availability and performance of external AI APIs are monitored."
            },
            "是否有SLA保障？": {
                "question": "Is there SLA guarantee?",
                "explanation": "This question assesses whether external AI APIs have Service Level Agreement (SLA) guarantees for availability and performance."
            }
        }
    }
}
