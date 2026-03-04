# Interactive Features - Claude CLI Style

## Overview

The LLM Security Consultant now features Claude CLI-style keyboard navigation for a better user experience.

## Features

### 1. Category Selection (Multi-Select)

When starting an assessment, you can now select multiple risk categories using keyboard navigation:

- **↑/↓ Arrow Keys**: Move between options
- **Space**: Toggle selection (check/uncheck)
- **Enter**: Confirm selection
- **a**: Select all

Available categories:
- OWASP LLM Top 10
- AI Agent Top 10
- Model Security
- Operations & Deployment
- Privacy & Compliance
- Business Continuity
- Ethics & Bias
- Supply Chain
- Custom Risks

### 2. Answer Options (Single Select)

For each assessment question, you can select from predefined answers:

- **↑/↓ Arrow Keys**: Move between options
- **Enter**: Confirm selection

Answer types automatically detected:
- **Yes/No**: Yes, No, Partially, Unknown, Custom input
- **Implementation Status**: Fully, Mostly, Partially, Planned, Not implemented
- **Frequency**: Always, Usually, Sometimes, Rarely, Never
- **Quality**: Excellent, Good, Fair, Poor, None
- **Monitoring**: Real-time, Regular, Occasional, Manual, None
- **Testing**: Comprehensive, Regular, Basic, Minimal, None

### 3. Custom Input

Every question includes a "Custom input..." option that allows you to provide your own answer when the predefined options don't fit.

## Usage

### Starting an Assessment

```bash
python start.py
```

Then type `start` and press Enter.

### Interactive Flow

1. **Select Categories**: Use arrow keys and space to select risk categories
2. **Answer Questions**: Use arrow keys to select answers for each question
3. **Custom Answers**: Select "Custom input..." to provide your own answer
4. **Skip Questions**: Press Ctrl+C to skip a question

## Technical Details

### Implementation

- **Library**: questionary (Python interactive prompts)
- **Style**: Custom styling matching Claude CLI appearance
- **Encoding**: UTF-8 support for Windows terminals

### Files

- `core/interactive_selector.py`: Interactive selection implementation
- `core/category_selector.py`: Risk category management
- `core/answer_options.py`: Predefined answer options
- `cli/interactive.py`: CLI integration

## Benefits

1. **Faster Input**: Keyboard navigation is faster than typing
2. **Consistency**: Predefined options ensure consistent data
3. **Flexibility**: Custom input option for edge cases
4. **Better UX**: Visual feedback and intuitive controls
5. **Scoring**: Predefined options have score impacts for better analysis

## Example Session

```
🔍 开始安全评估

? 请选择要评估的风险类别 (方向键移动，空格勾选，回车确认，a全选)
 ❯ ○ OWASP LLM Top 10 (10个) - OWASP大语言模型十大风险
   ○ AI Agent Top 10 (10个) - AI Agent特定的十大安全风险
   ○ 模型安全 (3个) - AI模型特定安全风险
   ○ 运维与部署 (3个) - 运维和部署安全风险
   ...

[After selection]

? 是否实施了输入验证？ (方向键移动，回车确认)
 ❯ 是
   否
   部分实施
   不确定
   自定义输入...
```

## Troubleshooting

### Windows Encoding Issues

If you see encoding errors, ensure UTF-8 is configured:

```python
import sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
```

Or set environment variable:
```bash
set PYTHONIOENCODING=utf-8
```

### Non-Interactive Environments

The system automatically falls back to text input in non-interactive environments (like CI/CD pipelines).

## Future Enhancements

- [ ] Preset templates for quick category selection
- [ ] Search/filter in category selection
- [ ] Progress indicators during assessment
- [ ] Keyboard shortcuts for common actions
- [ ] History navigation for previous answers
