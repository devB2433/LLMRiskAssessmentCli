# LLM Security Consultant

AI Agent Security Assessment Platform - Based on OWASP LLM Top 10 and AI Agent Security Best Practices

## Features

- 🌍 **Bilingual Support**: Full Chinese and English interface with language selection at startup
- 🔍 **Interactive Security Assessment**: Claude-like command-line interactive experience
- 📊 **Comprehensive Risk Analysis**: Integrates OWASP LLM Top 10, AI Agent Top 10, and Extended Security Risks
- 🤖 **AI-Assisted Consulting**: Integrated with ZHIPU AI (GLM-4-Plus) for intelligent analysis and personalized recommendations
- 📝 **Multi-Format Reports**: Supports Markdown, HTML, and JSON output
- 👥 **Dual Mode Support**: Consultant deep assessment + User self-check
- 🎯 **Smart Mode**: Intelligently skips questions based on previous answers

## Quick Start

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

```bash
export ZHIPUAI_API_KEY="your-api-key"
```

Get API key: https://open.bigmodel.cn/

### Launch CLI

**Recommended:**
```bash
python start.py
```

The program will prompt you to select your preferred language (Chinese/English) at startup.

**Or use module mode:**
```bash
python -m cli.main
```

For detailed startup instructions, see [HOW_TO_START.md](HOW_TO_START.md)

## Assessment Coverage

### OWASP LLM Top 10 (40 questions)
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

### AI Agent Specific Risks (40 questions)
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

### Extended Security Risks (55 questions)
- **Model Security**: Model Poisoning, Adversarial Examples, Model Inversion
- **Operations**: Deployment Security, Monitoring, Model Drift
- **Privacy**: Data Privacy, Cross-border Data Transfer
- **Compliance**: Regulatory Compliance
- **Business Continuity**: Disaster Recovery, Vendor Lock-in
- **Ethics**: Bias and Fairness, Transparency, Accountability
- **Supply Chain**: Third-party Model Risks, External API Dependency

**Total: 135 comprehensive security assessment questions**

## Project Structure

```
├── cli/              # Interactive command-line tool
├── core/             # Core assessment engine
├── knowledge/        # Security knowledge base
│   ├── zh/          # Chinese configurations
│   └── en/          # English configurations
├── reports/          # Report generators
├── doc/              # Documentation
├── scripts/          # Utility scripts
└── tests/            # Test cases
```

## Use Cases

1. **Security Consultants**: Assess client AI Agent security through interactive Q&A
2. **Development Teams**: Self-service security checklist
3. **Security Audits**: Generate professional risk assessment reports

## Tech Stack

- Python 3.8+
- Rich (Terminal UI)
- Questionary (Interactive prompts)
- ZHIPU AI (GLM-4-Plus)
- Jinja2 (Report templates)

## Language Support

The system supports both Chinese and English:
- All 135 questions are available in both languages
- Risk descriptions and explanations are fully translated
- Reports can be generated in the selected language
- Language selection at program startup

## Custom Risks

You can extend the assessment with your own custom risks:

1. Use the example template: `custom_risks.example.yaml`
2. Create your own: `custom_risks.yaml`
3. Load custom risks: `python start.py --custom-risks your_risks.yaml`

See [HOW_TO_START.md](HOW_TO_START.md) for more details.

## License

MIT License

