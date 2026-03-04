# 可扩展配置使用指南

## 快速开始

### 1. 创建配置文件

```bash
python start.py --create-config
```

这会创建 `config.yaml` 文件，包含所有可配置选项。

### 2. 创建自定义风险模板

```bash
python start.py --create-risk-template
```

这会创建 `custom_risks.yaml` 模板文件。

### 3. 使用自定义配置启动

```bash
python start.py --config config.yaml --custom-risks custom_risks.yaml
```

## 配置文件说明

### config.yaml

```yaml
# 全局配置
global:
  language: zh              # 界面语言
  enable_llm_analysis: true # 启用AI分析
  auto_save: true           # 自动保存
  save_interval: 5          # 保存间隔

# 评分配置
scoring:
  algorithm: weighted       # 评分算法
  pass_threshold: 60        # 及格线
  severity_weights:         # 严重程度权重
    Critical: 2.0
    High: 1.5
    Medium: 1.0
    Low: 0.5

# 报告配置
reporting:
  default_format: markdown  # 默认格式
  include_llm_analysis: true
  include_recommendations: true
  output_directory: reports_output
```

## 自定义风险

### 基本结构

```yaml
custom_risks:
  - id: CUSTOM01                    # 唯一ID
    name: "Risk Name"               # 英文名称
    name_zh: "风险名称"             # 中文名称
    severity: High                  # Critical/High/Medium/Low
    enabled: true                   # 是否启用

    description: "Description"
    description_zh: "描述"

    assessment_questions:
      - "问题1？"
      - "问题2？"
```

### 高级配置

```yaml
custom_risks:
  - id: CUSTOM01
    name: "API Security"
    name_zh: "API安全"
    severity: High
    enabled: true

    # 详细问题配置
    assessment_questions:
      - question: "Question in English?"
        question_zh: "中文问题？"
        weight: 1.0        # 权重（影响评分）
        required: true     # 是否必答

      - question: "Another question?"
        question_zh: "另一个问题？"
        weight: 0.5
        required: false

    # 自定义评分规则
    scoring:
      positive_keywords: ["yes", "有", "是"]
      negative_keywords: ["no", "没有", "否"]
      base_score: 50

    # 示例和影响
    examples:
      - "Example 1"
      - "示例1"

    impact:
      - "Impact 1"
      - "影响1"

    # 修复建议
    mitigation:
      - "Fix step 1"
      - "修复步骤1"
```

## 使用示例

### 示例1: 添加公司特定风险

创建 `company_risks.yaml`:

```yaml
custom_risks:
  - id: COMPANY01
    name: "Internal API Security"
    name_zh: "内部API安全"
    severity: Critical
    enabled: true

    assessment_questions:
      - "内部API是否需要认证？"
      - "是否有API访问日志？"
      - "是否定期审查API权限？"
```

使用:
```bash
python start.py --custom-risks company_risks.yaml
```

### 示例2: 行业特定评估

创建 `healthcare_risks.yaml`:

```yaml
custom_risks:
  - id: HIPAA01
    name: "HIPAA Compliance"
    name_zh: "HIPAA合规性"
    severity: Critical
    enabled: true

    assessment_questions:
      - "是否加密患者数据？"
      - "是否有访问审计日志？"
      - "是否实施了最小权限原则？"
```

### 示例3: 快速检查配置

创建 `quick_config.yaml`:

```yaml
global:
  language: zh
  enable_llm_analysis: false  # 快速模式不用AI
  auto_save: false

scoring:
  pass_threshold: 70  # 更高的标准
```

使用:
```bash
python start.py --config quick_config.yaml
```

## 命令行选项

```bash
# 查看帮助
python start.py --help

# 指定语言
python start.py --lang en

# 使用配置文件
python start.py --config my_config.yaml

# 加载自定义风险
python start.py --custom-risks my_risks.yaml

# 组合使用
python start.py --config config.yaml --custom-risks custom_risks.yaml --lang zh

# 创建模板
python start.py --create-config
python start.py --create-risk-template
```

## 最佳实践

### 1. 组织风险文件

```
project/
├── risks/
│   ├── owasp_custom.yaml      # OWASP扩展
│   ├── company_specific.yaml  # 公司特定
│   ├── industry.yaml          # 行业特定
│   └── compliance.yaml        # 合规要求
└── configs/
    ├── quick.yaml             # 快速检查
    ├── full.yaml              # 完整评估
    └── production.yaml        # 生产环境
```

### 2. 版本控制

将配置文件加入Git:
```bash
git add risks/*.yaml configs/*.yaml
git commit -m "Add custom security assessment configs"
```

### 3. 团队共享

```bash
# 导出当前配置
python start.py --config config.yaml > team_config.yaml

# 团队成员使用
python start.py --config team_config.yaml
```

### 4. 渐进式定制

1. 从默认配置开始
2. 添加1-2个自定义风险测试
3. 逐步扩展到完整的自定义评估
4. 定期审查和更新配置

## 高级功能

### 禁用特定风险

```yaml
custom_risks:
  - id: CUSTOM01
    enabled: false  # 临时禁用
```

### 调整评分权重

```yaml
scoring:
  severity_weights:
    Critical: 3.0  # 增加关键风险权重
    High: 2.0
    Medium: 1.0
    Low: 0.3       # 降低低风险权重
```

### 自定义报告目录

```yaml
reporting:
  output_directory: /path/to/reports
  default_format: html  # 改为HTML格式
```

## 故障排除

### 配置文件无效

```bash
# 检查YAML语法
python -c "import yaml; yaml.safe_load(open('config.yaml'))"
```

### 自定义风险未加载

1. 检查文件路径是否正确
2. 确认 `enabled: true`
3. 验证YAML格式

### 评分异常

检查 `scoring` 配置中的权重设置。

## 示例场景

### 场景1: 金融行业评估

```yaml
custom_risks:
  - id: FIN01
    name: "PCI DSS Compliance"
    severity: Critical
    assessment_questions:
      - "是否符合PCI DSS要求？"
      - "支付数据是否加密？"
      - "是否有定期安全审计？"
```

### 场景2: 云服务评估

```yaml
custom_risks:
  - id: CLOUD01
    name: "Cloud Security"
    severity: High
    assessment_questions:
      - "是否使用云服务商的安全功能？"
      - "数据是否在传输中加密？"
      - "是否有灾难恢复计划？"
```

### 场景3: 开发团队自查

```yaml
global:
  language: zh
  enable_llm_analysis: false  # 开发阶段不需要

custom_risks:
  - id: DEV01
    name: "Code Security"
    severity: Medium
    assessment_questions:
      - "是否进行代码审查？"
      - "是否使用静态代码分析？"
      - "是否有安全测试？"
```

---

**提示**: 查看 `config.example.yaml` 和 `custom_risks.example.yaml` 获取更多示例！
