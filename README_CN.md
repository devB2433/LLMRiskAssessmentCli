# LLM 安全顾问

AI Agent 安全评估平台 - 基于 OWASP LLM Top 10 和 AI Agent 安全最佳实践

## 功能特性

- 🌍 **双语支持**: 完整的中英文界面，启动时可选择语言
- 🔍 **交互式安全评估**: 类似 Claude 的命令行交互体验
- 📊 **综合风险分析**: 整合 OWASP LLM Top 10、AI Agent Top 10 和扩展安全风险
- 🤖 **AI 辅助咨询**: 集成智谱 AI (GLM-4-Plus) 提供智能分析和个性化建议
- 📝 **多格式报告**: 支持 Markdown、HTML 和 JSON 输出
- 👥 **双模式支持**: 咨询人员深度评估 + 用户自助检查
- 🎯 **智能模式**: 根据之前的答案智能跳过问题

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置 API 密钥

```bash
export ZHIPUAI_API_KEY="your-api-key"
```

获取 API 密钥: https://open.bigmodel.cn/

### 启动 CLI

**推荐方式:**
```bash
python start.py
```

程序启动时会提示您选择首选语言（中文/英文）。

**或使用模块方式:**
```bash
python -m cli.main
```

详细启动说明请查看 [HOW_TO_START.md](HOW_TO_START.md)

## 评估覆盖范围

### OWASP LLM Top 10 (40 个问题)
- LLM01: 提示词注入
- LLM02: 不安全的输出处理
- LLM03: 训练数据投毒
- LLM04: 模型拒绝服务
- LLM05: 供应链漏洞
- LLM06: 敏感信息泄露
- LLM07: 不安全的插件设计
- LLM08: 过度代理
- LLM09: 过度依赖
- LLM10: 模型窃取

### AI Agent 特定风险 (40 个问题)
- AGENT01: 未授权操作
- AGENT02: Agent 中的提示词注入
- AGENT03: 工具/函数滥用
- AGENT04: 数据泄露
- AGENT05: 监控不足
- AGENT06: 缺乏人工监督
- AGENT07: 不安全的工具集成
- AGENT08: 上下文窗口攻击
- AGENT09: Agent 劫持
- AGENT10: 级联故障

### 扩展安全风险 (55 个问题)
- **模型安全**: 模型投毒、对抗样本、模型逆向
- **运维安全**: 部署安全、监控、模型漂移
- **隐私保护**: 数据隐私、跨境数据传输
- **合规性**: 法规合规
- **业务连续性**: 灾难恢复、供应商锁定
- **伦理**: 偏见与公平性、透明度、问责制
- **供应链**: 第三方模型风险、外部 API 依赖

**总计: 135 个全面的安全评估问题**

## 项目结构

```
├── cli/              # 交互式命令行工具
├── core/             # 核心评估引擎
├── knowledge/        # 安全知识库
│   ├── zh/          # 中文配置
│   └── en/          # 英文配置
├── reports/          # 报告生成器
├── doc/              # 文档
├── scripts/          # 实用脚本
└── tests/            # 测试用例
```

## 使用场景

1. **安全咨询人员**: 通过交互式问答评估客户 AI Agent 安全状况
2. **开发团队**: 自助式安全检查清单
3. **安全审计**: 生成专业的风险评估报告

## 技术栈

- Python 3.8+
- Rich (终端 UI)
- Questionary (交互式提示)
- ZHIPU AI (GLM-4-Plus)
- Jinja2 (报告模板)

## 语言支持

系统支持中英文双语:
- 所有 135 个问题均提供中英文版本
- 风险描述和解释完全翻译
- 可以用所选语言生成报告
- 程序启动时选择语言

## 自定义风险

您可以使用自己的自定义风险扩展评估:

1. 使用示例模板: `custom_risks.example.yaml`
2. 创建您自己的: `custom_risks.yaml`
3. 加载自定义风险: `python start.py --custom-risks your_risks.yaml`

详见 [HOW_TO_START.md](HOW_TO_START.md)

## 许可证

MIT License
