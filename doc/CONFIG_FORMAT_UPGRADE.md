# 配置文件格式升级方案

## 升级日期
2026-03-04

## 升级目标

1. **添加中文问题翻译** - 所有问题都有 `question_zh` 字段
2. **答案选项与问题合并** - 每个问题都有自己的 `answer_options` 数组
3. **定制化答案选项** - 根据每个问题的特点设计专属答案，而不是使用通用类型

## 新格式示例

### 问题结构（v2.0）

```json
{
  "question": "Do you validate and sanitize all user inputs?",
  "question_zh": "是否验证和清理所有用户输入？",
  "answer_options": [
    {
      "value": "comprehensive",
      "label": "Yes, comprehensive validation",
      "label_zh": "是，全面验证",
      "description": "All inputs validated with whitelist patterns...",
      "description_zh": "所有输入都使用白名单模式验证...",
      "score_impact": 1.0
    },
    {
      "value": "basic",
      "label": "Yes, basic validation",
      "label_zh": "是，基础验证",
      "description": "Basic input validation like length limits...",
      "description_zh": "基础输入验证，如长度限制...",
      "score_impact": 0.5
    }
  ]
}
```

### 旧格式（v1.0）

```json
{
  "assessment_questions": [
    "Do you validate and sanitize all user inputs?"
  ]
}
```

## 改进优势

### 1. 集中维护
- 问题、翻译、答案选项都在同一个地方
- 修改时不需要在多个文件间切换
- 减少维护错误

### 2. 定制化答案
- 每个问题都有针对性的答案选项
- 答案描述更清晰，帮助用户理解
- 评分更精确

### 3. 多语言支持
- 问题和答案都有中英文版本
- 易于扩展到其他语言

## 答案选项设计原则

### 1. 技术问题（如输入验证）
- **全面实施** (1.0分) - 详细描述完整的实施方案
- **基础实施** (0.5分) - 描述基本的实施方案
- **部分实施** (0.2分) - 只实施了一部分
- **未实施** (-1.0分) - 完全没有实施
- **不确定** (-0.5分) - 不清楚实施情况

### 2. 监控问题
- **实时自动监控** (1.0分) - 自动化实时监控
- **定期人工审查** (0.4分) - 定期手动检查
- **无监控** (-1.0分) - 没有监控
- **不确定** (-0.5分)

### 3. 是否问题（简单）
- **是，已实施** (1.0分)
- **否，未实施** (-1.0分)
- **不确定** (-0.5分)

### 4. 频率问题
- **总是** (1.0分)
- **通常** (0.7分)
- **有时** (0.3分)
- **很少** (-0.3分)
- **从不** (-1.0分)

## 实施计划

### 阶段1：创建新格式配置文件（已完成示例）
- ✅ 创建 `owasp_llm_top10_v2.json` 示例
- ⏳ 完成所有 OWASP LLM Top 10 问题（40个）
- ⏳ 完成所有 AI Agent 问题（40个）
- ⏳ 完成所有 Extended 问题（55个）

### 阶段2：修改代码支持新格式
- ⏳ 修改 `knowledge_base.py` 支持新格式
- ⏳ 修改 `assessment.py` 读取问题和答案选项
- ⏳ 修改 `interactive.py` 使用配置文件中的答案选项
- ⏳ 删除 `answer_options.py` 中的硬编码选项

### 阶段3：测试和迁移
- ⏳ 测试新格式加载
- ⏳ 测试答案选项显示
- ⏳ 测试评分计算
- ⏳ 删除旧格式配置文件

## 工作量估算

- **配置文件编写**：135个问题 × 5分钟 = 11小时
- **代码修改**：4小时
- **测试**：2小时
- **总计**：约17小时

## 示例对比

### 旧方式（分散维护）
```
# knowledge/owasp_llm_top10.json
"assessment_questions": ["Do you validate inputs?"]

# core/answer_options.py
COMMON_OPTIONS = {
  'yes_no': [
    AnswerOption('yes', 'Yes', '是'),
    AnswerOption('no', 'No', '否')
  ]
}

# core/question_enhancer.py
"Do you validate inputs?": {
  "explanation_zh": "这个问题评估..."
}
```

### 新方式（集中维护）
```json
{
  "question": "Do you validate inputs?",
  "question_zh": "是否验证输入？",
  "answer_options": [
    {
      "value": "comprehensive",
      "label": "Yes, comprehensive",
      "label_zh": "是，全面验证",
      "description": "All inputs validated...",
      "score_impact": 1.0
    }
  ]
}
```

## 下一步

1. 是否继续完成所有135个问题的新格式配置？
2. 还是先完成一个完整的风险类别（如 LLM01-LLM10）作为试点？
