# 数据隔离方案 - 独立的中英文配置文件

## 问题分析

当前问题：
1. ❌ 问题解读和提示只有中文，没有英文
2. ❌ 配置文件混合中英文，维护困难
3. ❌ 在内存中做语言转换，不够清晰

## 新方案：完全独立的配置文件

### 目录结构

```
knowledge/
├── zh/                          # 中文配置文件
│   ├── owasp_llm_top10.json    # 只包含中文
│   ├── ai_agent_risks.json     # 只包含中文
│   ├── extended_risks.json     # 只包含中文
│   └── question_enhancements.json  # 问题解读和提示（中文）
│
└── en/                          # 英文配置文件
    ├── owasp_llm_top10.json    # 只包含英文
    ├── ai_agent_risks.json     # 只包含英文
    ├── extended_risks.json     # 只包含英文
    └── question_enhancements.json  # 问题解读和提示（英文）
```

### 配置文件格式（单语言）

**中文配置 (knowledge/zh/owasp_llm_top10.json):**
```json
{
  "version": "3.0",
  "language": "zh",
  "risks": [
    {
      "id": "LLM01",
      "name": "提示注入",
      "severity": "严重",
      "description": "攻击者通过精心设计的输入覆盖或操纵LLM的系统提示...",
      "assessment_questions": [
        {
          "question": "是否在传递给LLM之前验证和清理所有用户输入？",
          "explanation": "这个问题评估您是否对用户输入进行验证和清理...",
          "hints": [
            "请从以下方面思考：1) 验证范围...",
            "考虑使用白名单验证..."
          ],
          "answer_options": [
            {
              "value": "comprehensive",
              "label": "是，全面验证",
              "description": "所有输入都使用白名单模式、长度限制和特殊字符过滤进行验证",
              "score_impact": 1.0
            }
          ]
        }
      ]
    }
  ]
}
```

**英文配置 (knowledge/en/owasp_llm_top10.json):**
```json
{
  "version": "3.0",
  "language": "en",
  "risks": [
    {
      "id": "LLM01",
      "name": "Prompt Injection",
      "severity": "Critical",
      "description": "Attackers manipulate LLM system prompts through crafted inputs...",
      "assessment_questions": [
        {
          "question": "Do you validate and sanitize all user inputs before passing to the LLM?",
          "explanation": "This question assesses whether you validate and sanitize user inputs...",
          "hints": [
            "Consider these aspects: 1) Validation scope...",
            "Use whitelist validation..."
          ],
          "answer_options": [
            {
              "value": "comprehensive",
              "label": "Yes, comprehensive validation",
              "description": "All inputs validated with whitelist patterns, length limits, and special character filtering",
              "score_impact": 1.0
            }
          ]
        }
      ]
    }
  ]
}
```

### 数据模型（单语言）

```python
@dataclass
class AnswerOption:
    value: str
    label: str              # 单语言
    description: str = ""   # 单语言
    score_impact: float = 0.0

@dataclass
class AssessmentQuestion:
    question: str           # 单语言
    explanation: str = ""   # 问题解读（单语言）
    hints: List[str] = field(default_factory=list)  # 提示（单语言）
    answer_options: List[AnswerOption] = field(default_factory=list)

@dataclass
class SecurityRisk:
    id: str
    name: str              # 单语言
    severity: str          # 单语言（"严重"或"Critical"）
    description: str       # 单语言
    examples: List[str]
    impact: List[str]
    mitigation: List[str]
    assessment_questions: List[AssessmentQuestion]
```

### 加载逻辑

```python
class KnowledgeBase:
    def __init__(self, language: str = 'zh'):
        self.language = language
        # 根据语言加载对应目录的配置文件
        self.knowledge_dir = Path(__file__).parent.parent / "knowledge" / language
        self._load_knowledge()

    def _load_knowledge(self):
        # 加载 knowledge/{language}/owasp_llm_top10.json
        owasp_path = self.knowledge_dir / "owasp_llm_top10.json"
        if owasp_path.exists():
            with open(owasp_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # 直接加载，不需要语言转换
                self.owasp_risks = [
                    SecurityRisk.from_dict(risk) for risk in data['risks']
                ]
```

## 优势

### 1. 数据完全隔离
- ✅ 中文配置只包含中文
- ✅ 英文配置只包含英文
- ✅ 没有混合字段（name/name_zh）

### 2. 代码极简
- ✅ 不需要在代码中判断语言
- ✅ 不需要字段提取逻辑
- ✅ 直接加载即用

### 3. 维护方便
- ✅ 修改中文不影响英文
- ✅ 修改英文不影响中文
- ✅ 可以独立翻译和审校

### 4. 扩展容易
- ✅ 添加新语言只需创建新目录
- ✅ 不需要修改代码

## 实施步骤

### 阶段1：创建目录结构
```bash
mkdir -p knowledge/zh
mkdir -p knowledge/en
```

### 阶段2：生成独立配置文件
- 从现有的双语配置文件中提取中文数据 → knowledge/zh/
- 从现有的双语配置文件中提取英文数据 → knowledge/en/

### 阶段3：添加问题解读和提示
- 将 QuestionEnhancer 的数据移到配置文件中
- 创建英文版本的问题解读和提示

### 阶段4：简化代码
- 移除所有语言判断逻辑
- 移除字段提取逻辑
- 直接加载对应语言的配置文件

## 对比

### 旧方案（双语配置）
```
knowledge/
├── owasp_llm_top10_v2.json  (包含 name + name_zh)
├── ai_agent_risks_v2.json   (包含 name + name_zh)
└── extended_risks_v2.json   (包含 name + name_zh)

问题：
- 配置文件臃肿
- 需要在代码中提取字段
- 问题解读和提示硬编码在代码中
```

### 新方案（独立配置）
```
knowledge/
├── zh/
│   ├── owasp_llm_top10.json  (只有中文)
│   ├── ai_agent_risks.json   (只有中文)
│   └── extended_risks.json   (只有中文)
└── en/
    ├── owasp_llm_top10.json  (只有英文)
    ├── ai_agent_risks.json   (只有英文)
    └── extended_risks.json   (只有英文)

优势：
- 配置文件清晰
- 代码简单，直接加载
- 所有数据都在配置文件中
```

## 时间估算

- 创建目录结构：5分钟
- 生成中文配置文件：30分钟
- 生成英文配置文件：30分钟
- 添加英文问题解读和提示：2小时
- 修改代码：30分钟
- 测试：30分钟

总计：约4小时
