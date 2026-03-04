# 评估配置系统设计

## 概述

支持用户自定义评估点、问题和风险类型的可扩展配置系统。

## 配置文件结构

### 1. 自定义风险配置 (custom_risks.yaml)

```yaml
custom_risks:
  - id: CUSTOM01
    name: "Custom Risk Name"
    name_zh: "自定义风险名称"
    category: "custom"  # owasp, agent, custom
    severity: "High"
    enabled: true
    description: "Risk description"
    description_zh: "风险描述"

    # 自定义评估问题
    assessment_questions:
      - question: "Question 1?"
        question_zh: "问题1？"
        weight: 1.0  # 权重，影响评分
        required: true

      - question: "Question 2?"
        question_zh: "问题2？"
        weight: 0.5
        required: false

    # 评分规则
    scoring:
      positive_keywords: ["yes", "implemented", "有", "已实施"]
      negative_keywords: ["no", "missing", "没有", "缺少"]
      base_score: 50

    # 修复建议
    mitigation:
      - "Mitigation step 1"
      - "修复步骤1"
```

### 2. 评估模板配置 (assessment_templates.yaml)

```yaml
templates:
  # 快速评估模板
  - id: "quick_check"
    name: "快速检查"
    name_en: "Quick Check"
    description: "仅评估关键风险"
    risks:
      - LLM01  # Prompt Injection
      - LLM06  # Sensitive Information Disclosure
      - AGENT01  # Tool/API Misuse
    max_questions_per_risk: 2

  # 完整评估模板
  - id: "comprehensive"
    name: "综合评估"
    name_en: "Comprehensive Assessment"
    description: "评估所有风险"
    risks: "all"
    max_questions_per_risk: null  # 所有问题

  # 自定义模板
  - id: "my_custom_template"
    name: "我的自定义评估"
    risks:
      - LLM01
      - CUSTOM01
    custom_questions:
      - risk_id: LLM01
        additional_questions:
          - "你的自定义问题？"
```

### 3. 评估配置 (assessment_config.yaml)

```yaml
# 全局配置
global:
  language: "zh"
  enable_llm_analysis: true
  auto_save: true
  save_interval: 5  # 每5个问题自动保存

# 评分配置
scoring:
  algorithm: "weighted"  # weighted, simple, custom
  pass_threshold: 60
  severity_weights:
    Critical: 2.0
    High: 1.5
    Medium: 1.0
    Low: 0.5

# 报告配置
reporting:
  default_format: "markdown"
  include_llm_analysis: true
  include_recommendations: true
  output_directory: "reports_output"

# 插件配置
plugins:
  enabled: true
  directory: "plugins"
  auto_load: true
```

## 使用方式

### 方式1: 使用配置文件

```bash
# 使用自定义配置启动
python start.py --config my_config.yaml

# 使用特定模板
python start.py --template quick_check

# 加载自定义风险
python start.py --custom-risks my_risks.yaml
```

### 方式2: 通过CLI命令

```
> config load my_config.yaml
> config set language en
> config show
> template list
> template use quick_check
```

### 方式3: 编程方式

```python
from core import KnowledgeBase, AssessmentEngine
from core.config import ConfigManager

# 加载配置
config = ConfigManager()
config.load_file('my_config.yaml')

# 加载自定义风险
kb = KnowledgeBase()
kb.load_custom_risks('custom_risks.yaml')

# 使用模板
engine = AssessmentEngine(kb, template='quick_check')
```

## 扩展点

### 1. 自定义评分算法

```python
# plugins/custom_scoring.py
from core.plugins import ScoringPlugin

class MyCustomScoring(ScoringPlugin):
    def calculate_score(self, answers, risk):
        # 自定义评分逻辑
        return score
```

### 2. 自定义问题生成器

```python
# plugins/question_generator.py
from core.plugins import QuestionPlugin

class DynamicQuestions(QuestionPlugin):
    def generate_questions(self, risk, context):
        # 根据上下文动态生成问题
        return questions
```

### 3. 自定义报告格式

```python
# plugins/custom_report.py
from core.plugins import ReportPlugin

class CustomReport(ReportPlugin):
    def generate(self, results):
        # 自定义报告格式
        return report_content
```

## 配置优先级

1. 命令行参数（最高优先级）
2. 用户配置文件 (~/.llm_security/config.yaml)
3. 项目配置文件 (./config.yaml)
4. 默认配置（最低优先级）

## 配置管理命令

```bash
# 创建配置文件
python start.py config init

# 编辑配置
python start.py config edit

# 验证配置
python start.py config validate

# 导出配置
python start.py config export > my_config.yaml

# 导入配置
python start.py config import my_config.yaml
```

## 示例：添加自定义风险

1. 创建 `my_risks.yaml`:
```yaml
custom_risks:
  - id: MYAPP01
    name: "API Rate Limiting"
    name_zh: "API速率限制"
    severity: "Medium"
    assessment_questions:
      - "是否实施了API速率限制？"
      - "是否有监控和告警机制？"
```

2. 加载并使用:
```bash
python start.py --custom-risks my_risks.yaml
```

## 优势

1. **灵活性**: 用户可以完全自定义评估内容
2. **可扩展**: 支持插件系统
3. **可复用**: 配置文件可以分享和版本控制
4. **渐进式**: 可以从默认配置开始，逐步定制
5. **向后兼容**: 不影响现有功能

## 实现计划

1. 创建配置管理模块
2. 实现YAML配置加载器
3. 添加模板系统
4. 实现插件架构
5. 更新CLI支持配置命令
6. 添加配置验证
7. 编写配置文档和示例
