# 使用指南 / User Guide

## 快速开始 / Quick Start

### 1. 启动程序 / Launch Program

```bash
python start.py
```

选择语言 / Select language:
- 🇨🇳 中文 (Chinese)
- 🇺🇸 English

### 2. 选择评估模式 / Select Assessment Mode

**标准模式 (Standard Mode)**
- 回答所有 135 个问题
- 全面的安全评估
- 适合深度审计

**智能模式 (Smart Mode)**
- 根据答案智能跳过问题
- 更快的评估流程
- 适合快速检查

### 3. 回答问题 / Answer Questions

每个问题提供以下选项 / Each question provides:
- ✅ 是 / Yes
- ❌ 否 / No
- ❓ 不确定 / Unknown
- ✏️ 自定义输入 / Custom Input

### 4. 查看结果 / View Results

评估完成后，您将看到 / After assessment:
- 总体安全评分 / Overall security score
- 风险分布 / Risk distribution
- 详细建议 / Detailed recommendations

### 5. 生成报告 / Generate Report

支持的格式 / Supported formats:
- Markdown (.md)
- HTML (.html)
- JSON (.json)

## 评估范围 / Assessment Coverage

### OWASP LLM Top 10 (40 问题 / questions)
核心 LLM 安全风险 / Core LLM security risks

### AI Agent 特定风险 / AI Agent Specific Risks (40 问题 / questions)
Agent 特定漏洞 / Agent-specific vulnerabilities

### 扩展安全风险 / Extended Security Risks (55 问题 / questions)
- 模型安全 / Model Security
- 运维安全 / Operations
- 隐私保护 / Privacy
- 合规性 / Compliance
- 业务连续性 / Business Continuity
- 伦理 / Ethics
- 供应链 / Supply Chain

**总计 / Total: 135 个全面的安全评估问题 / comprehensive security questions**

## 高级功能 / Advanced Features

### 使用配置文件 / Use Configuration File

```bash
python start.py --config config.yaml
```

### 加载自定义风险 / Load Custom Risks

```bash
python start.py --custom-risks custom_risks.yaml
```

### 直接指定语言 / Specify Language Directly

```bash
# 中文
python start.py --lang zh

# English
python start.py --lang en
```

## 提示 / Tips

1. **准备充分 / Be Prepared**: 在开始评估前，准备好相关文档和信息 / Have relevant documentation and information ready before starting
2. **诚实回答 / Answer Honestly**: 诚实的答案才能得到准确的评估 / Honest answers lead to accurate assessments
3. **保存报告 / Save Reports**: 定期保存评估报告以跟踪改进 / Regularly save assessment reports to track improvements
4. **使用智能模式 / Use Smart Mode**: 对于快速检查，使用智能模式节省时间 / For quick checks, use smart mode to save time

## 获取帮助 / Get Help

```bash
python start.py --help
```

## 常见问题 / FAQ

**Q: 评估需要多长时间？/ How long does the assessment take?**
A: 标准模式约 30-45 分钟，智能模式约 15-20 分钟 / Standard mode: ~30-45 min, Smart mode: ~15-20 min

**Q: 可以暂停评估吗？/ Can I pause the assessment?**
A: 目前不支持暂停，建议一次性完成 / Currently not supported, recommend completing in one session

**Q: 如何添加自定义问题？/ How to add custom questions?**
A: 参考 `custom_risks.example.yaml` 创建自定义风险配置 / Refer to `custom_risks.example.yaml` to create custom risk configurations

**Q: 报告保存在哪里？/ Where are reports saved?**
A: 默认保存在 `reports/` 目录 / Default location: `reports/` directory

## 支持 / Support

如有问题或建议，请提交 Issue / For questions or suggestions, please submit an Issue

---

**记住 / Remember**: 安全评估是持续的过程，定期重新评估以确保持续改进 / Security assessment is an ongoing process, regularly re-assess to ensure continuous improvement
