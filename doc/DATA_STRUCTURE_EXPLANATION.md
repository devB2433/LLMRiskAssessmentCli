# 数据结构说明

## 配置文件（磁盘存储）

配置文件采用**双语格式**，同时包含中英文数据：

```json
{
  "risks": [
    {
      "id": "LLM01",
      "name": "Prompt Injection",           // 英文名称
      "name_zh": "提示注入",                 // 中文名称
      "description": "...",                 // 英文描述
      "description_zh": "...",              // 中文描述
      "assessment_questions": [
        {
          "question": "Do you validate...",      // 英文问题
          "question_zh": "是否验证...",          // 中文问题
          "answer_options": [
            {
              "value": "comprehensive",
              "label": "Yes, comprehensive",     // 英文标签
              "label_zh": "是，全面验证",         // 中文标签
              "description": "...",              // 英文描述
              "description_zh": "...",           // 中文描述
              "score_impact": 1.0
            }
          ]
        }
      ]
    }
  ]
}
```

### 配置文件列表

1. `knowledge/owasp_llm_top10_v2_complete.json` - 40个问题（双语）
2. `knowledge/ai_agent_risks_v2.json` - 40个问题（双语）
3. `knowledge/extended_risks_v2.json` - 55个问题（双语）

**总计：135个问题，每个问题都有完整的中英文数据**

## 内存数据（运行时）

加载到内存后，数据模型只包含**单一语言**：

```python
@dataclass
class SecurityRisk:
    id: str
    name: str          # 只有一个name，根据语言选择
    description: str   # 只有一个description，根据语言选择
    # ... 其他字段

@dataclass
class AssessmentQuestion:
    question: str      # 只有一个question，根据语言选择
    answer_options: List[AnswerOption]

@dataclass
class AnswerOption:
    value: str
    label: str         # 只有一个label，根据语言选择
    description: str   # 只有一个description，根据语言选择
    score_impact: float
```

## 加载过程

```python
# 用户选择语言
language = 'zh'  # 或 'en'

# 加载知识库（自动提取对应语言）
kb = KnowledgeBase(language=language)

# 内存中的数据已经是单语言的
risk = kb.owasp_risks[0]
print(risk.name)  # 如果language='zh'，输出"提示注入"
                  # 如果language='en'，输出"Prompt Injection"
```

### 提取逻辑

```python
# 在 SecurityRisk.from_dict() 中
name = data.get('name_zh' if language == 'zh' else 'name')
description = data.get('description_zh' if language == 'zh' else 'description')
```

## 优势

### 1. 配置文件层面
- ✅ 单一数据源，易于维护
- ✅ 中英文数据在同一文件中，不会出现不同步
- ✅ 添加新语言只需在配置文件中添加新字段

### 2. 内存层面
- ✅ 内存占用减少50%（只加载需要的语言）
- ✅ 代码简洁，不需要到处判断语言
- ✅ 类型安全，避免字段混淆

### 3. 性能对比

**旧方案（双语都加载）：**
```python
# 配置文件大小：约160KB
# 内存占用：约160KB
# 代码：到处都是 if self.language == 'zh'
```

**新方案（按需加载）：**
```python
# 配置文件大小：约160KB（不变）
# 内存占用：约80KB（减少50%）
# 代码：直接使用，无需判断
```

## 数据流程图

```
配置文件（双语）
    ↓
KnowledgeBase(language='zh')
    ↓
SecurityRisk.from_dict(data, 'zh')
    ↓
提取中文字段：name_zh → name
    ↓
内存数据（单语言）
    ↓
业务代码直接使用 risk.name
```

## 示例对比

### 旧方案
```python
# 配置文件
{
  "name": "Prompt Injection",
  "name_zh": "提示注入"
}

# 内存数据
class SecurityRisk:
    name: str = "Prompt Injection"
    name_zh: str = "提示注入"

# 业务代码
display_name = risk.name_zh if language == 'zh' else risk.name
```

### 新方案
```python
# 配置文件（不变）
{
  "name": "Prompt Injection",
  "name_zh": "提示注入"
}

# 内存数据（单语言）
class SecurityRisk:
    name: str = "提示注入"  # 或 "Prompt Injection"

# 业务代码（简化）
display_name = risk.name  # 已经是正确的语言
```

## 总结

- **配置文件**：双语格式，包含完整的中英文数据（1套文件，2种语言）
- **内存数据**：单语言格式，根据用户选择只加载对应语言
- **业务代码**：无需判断语言，直接使用数据

这就是"数据与控制分离"的核心思想：
- 数据层：配置文件保持双语（便于维护）
- 加载层：根据语言提取对应字段（智能转换）
- 业务层：只看到单语言数据（简化逻辑）
