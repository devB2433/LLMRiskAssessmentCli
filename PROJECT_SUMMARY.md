# LLM Security Consultant - Project Summary

## Overview

A comprehensive AI Agent security assessment platform supporting bilingual (Chinese/English) interactive evaluations based on OWASP LLM Top 10 and AI Agent security best practices.

## Key Features

✅ **Bilingual Support**: Complete Chinese and English interface
✅ **135 Security Questions**: Comprehensive coverage across 3 major categories
✅ **Interactive CLI**: Claude-like command-line experience
✅ **Smart Assessment**: Intelligent question skipping based on answers
✅ **AI-Powered**: Integrated with ZHIPU AI for intelligent analysis
✅ **Multi-Format Reports**: Markdown, HTML, and JSON output
✅ **Custom Risks**: Extensible with user-defined risk assessments

## Assessment Coverage

### 1. OWASP LLM Top 10 (40 Questions)
- LLM01: Prompt Injection
- LLM02: Insecure Output Handling
- LLM03: Training Data Poisoning
- LLM04: Model Denial of Service
- LLM05: Supply Chain Vulnerabilities
- LLM06: Sensitive Information Disclosure
- LLM07: Insecure Plugin Design
- LLM08: Excessive Agency
- LLM09: Overreliance
- LLM10: Model Theft

### 2. AI Agent Specific Risks (40 Questions)
- AGENT01: Unauthorized Actions
- AGENT02: Prompt Injection in Agents
- AGENT03: Tool/Function Abuse
- AGENT04: Data Leakage
- AGENT05: Inadequate Monitoring
- AGENT06: Lack of Human Oversight
- AGENT07: Insecure Tool Integration
- AGENT08: Context Window Attacks
- AGENT09: Agent Hijacking
- AGENT10: Cascading Failures

### 3. Extended Security Risks (55 Questions)
- **Model Security** (10 questions): Model Poisoning, Adversarial Examples, Model Inversion
- **Operations** (11 questions): Deployment Security, Monitoring, Model Drift
- **Privacy** (7 questions): Data Privacy, Cross-border Data Transfer
- **Compliance** (4 questions): Regulatory Compliance
- **Business Continuity** (7 questions): Disaster Recovery, Vendor Lock-in
- **Ethics** (10 questions): Bias and Fairness, Transparency, Accountability
- **Supply Chain** (6 questions): Third-party Model Risks, External API Dependency

## Project Structure

```
llmSecurityConsultant/
├── start.py                    # Main entry point
├── cli/                        # Interactive CLI
│   ├── main.py                # Module entry
│   ├── interactive.py         # Interactive implementation
│   └── selector.py            # Selection utilities
├── core/                       # Core functionality
│   ├── models.py              # Data models
│   ├── knowledge_base.py      # Knowledge base loader
│   ├── assessment.py          # Assessment engine
│   └── question_enhancer.py   # Question enhancement
├── knowledge/                  # Knowledge base
│   ├── zh/                    # Chinese configurations
│   │   ├── owasp_llm_top10.json
│   │   ├── ai_agent_risks.json
│   │   └── extended_risks.json
│   └── en/                    # English configurations
│       ├── owasp_llm_top10.json
│       ├── ai_agent_risks.json
│       └── extended_risks.json
├── reports/                    # Report generators
│   ├── markdown_generator.py
│   ├── html_generator.py
│   └── json_generator.py
├── doc/                        # Documentation
│   └── HOW_TO_START.md
├── scripts/                    # Utility scripts
│   └── archive/               # Archived development scripts
├── custom_risks.yaml          # Custom risk template
├── custom_risks.example.yaml  # Custom risk examples
├── README.md                  # English README
├── README_CN.md               # Chinese README
├── HOW_TO_START.md            # Startup guide (Chinese)
├── HOW_TO_START_EN.md         # Startup guide (English)
└── USAGE_GUIDE.md             # User guide (Bilingual)
```

## Technical Stack

- **Python 3.8+**: Core language
- **Rich**: Terminal UI and formatting
- **Questionary**: Interactive prompts
- **ZHIPU AI**: GLM-4-Plus for intelligent analysis
- **Jinja2**: Report template engine

## Translation Work

All 135 questions have been professionally translated:
- Question text
- Explanations
- Risk names and descriptions
- Answer options

Translation files archived in `scripts/archive/`:
- translations_owasp.py (40 questions)
- translations_agent.py (40 questions)
- translations_extended.py (55 questions)

## Usage

### Basic Launch
```bash
python start.py
```

### Quick Launch with Language
```bash
# Chinese
python start.py --lang zh

# English
python start.py --lang en
```

### With Custom Risks
```bash
python start.py --custom-risks custom_risks.yaml
```

## Documentation

- **README.md**: English project overview
- **README_CN.md**: Chinese project overview
- **HOW_TO_START.md**: Startup guide (Chinese)
- **HOW_TO_START_EN.md**: Startup guide (English)
- **USAGE_GUIDE.md**: User guide (Bilingual)
- **PROJECT_SUMMARY.md**: This file

## Development History

1. Initial OWASP LLM Top 10 implementation
2. Added AI Agent specific risks
3. Extended with 55 additional security risks
4. Implemented bilingual support
5. Created language-specific configuration files
6. Translated all 135 questions to English
7. Added language selection at startup
8. Cleaned up development files
9. Updated documentation

## Future Enhancements

- Web interface
- More language support
- Integration with security scanning tools
- Automated remediation suggestions
- Historical trend analysis
- Team collaboration features

## License

MIT License

---

**Last Updated**: 2026-03-04
**Version**: 3.0
**Total Questions**: 135 (40 OWASP + 40 Agent + 55 Extended)
**Languages**: Chinese, English
