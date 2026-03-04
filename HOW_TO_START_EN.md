# How to Start the Program

## Single Entry Point

**start.py is the only entry point!**

## Launch Methods

### Method 1: Direct Run (Recommended)

```bash
python start.py
```

This will display the language selection interface:
```
Please select your language / 请选择语言:
  > 🇨🇳 中文 (Chinese)
    🇺🇸 English
(Use arrow keys, Enter to confirm / 使用方向键移动，回车确认)
```

### Method 2: Launch with Specified Language

If you already know which language to use, you can skip the selection:

```bash
# Use Chinese
python start.py --lang zh

# Use English
python start.py --lang en
```

## Other Options

### View Help

```bash
python start.py --help
```

### Use Configuration File

```bash
python start.py --config config.yaml
```

### Load Custom Risks

```bash
python start.py --custom-risks custom_risks.yaml
```

### Create Configuration Template

```bash
python start.py --create-config
```

### Create Custom Risk Template

```bash
python start.py --create-risk-template
```

## File Description

### Launch Files
- **start.py** - Main launch script (only entry point)
- cli/main.py - Module entry (only for `python -m cli.main`, redirects to start.py)

### Other Files
- scripts/archive/ - Archived development and translation scripts

## FAQ

### Q: Why is there a cli/main.py?
A: This is to support modular execution (`python -m cli.main`), but it redirects to start.py. **Recommended to use start.py directly**.

### Q: Which file should I use to start?
A: **Always use start.py**

### Q: How to quickly start Chinese version?
A: `python start.py --lang zh`

### Q: How to quickly start English version?
A: `python start.py --lang en`

## Complete Examples

```bash
# 1. Basic launch (will prompt for language selection)
python start.py

# 2. Launch in Chinese
python start.py --lang zh

# 3. Launch in English
python start.py --lang en

# 4. Launch with configuration file
python start.py --lang zh --config my_config.yaml

# 5. Load custom risks
python start.py --lang zh --custom-risks my_risks.yaml
```

## Project Structure

```
llmSecurityConsultant/
├── start.py              ← Main entry point (use this!)
├── cli/
│   ├── main.py          ← Module entry (redirects to start.py)
│   └── interactive.py   ← Interactive CLI implementation
├── core/                ← Core functionality modules
├── knowledge/           ← Knowledge base configuration files
│   ├── zh/             ← Chinese configurations
│   └── en/             ← English configurations
├── doc/                 ← Documentation
└── scripts/             ← Utility scripts
    └── archive/        ← Archived development scripts
```

## Assessment Coverage

The system includes **135 comprehensive security questions** across three categories:

1. **OWASP LLM Top 10** (40 questions) - Core LLM security risks
2. **AI Agent Specific Risks** (40 questions) - Agent-specific vulnerabilities
3. **Extended Security Risks** (55 questions) - Model security, operations, privacy, compliance, ethics, and supply chain

All questions are available in both Chinese and English with detailed explanations.

## Remember

**Just one command to start: `python start.py`**

It's that simple!
