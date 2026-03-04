# 代码适配分析和格式统一方案

## 问题1：为什么混用JSON和YAML？

### 当前情况
- **JSON格式**：`owasp_llm_top10.json`, `ai_agent_risks.json`
- **YAML格式**：`extended_risks.yaml`

### 原因分析
这是历史遗留问题，不同时期添加的配置使用了不同格式。

### 建议：统一使用JSON格式

**理由：**
1. **一致性** - 所有配置文件使用相同格式
2. **兼容性** - JSON是标准格式，所有语言都原生支持
3. **性能** - JSON解析比YAML快
4. **简单性** - 不需要额外的yaml库依赖
5. **已有基础** - 大部分配置已经是JSON

**行动：**
- 将 `extended_risks_v2.yaml` 转换为 `extended_risks_v2.json`
- 统一使用 `.json` 扩展名

## 问题2：代码需要哪些修改？

### 当前问题

#### 1. SecurityRisk数据类不支持新格式
```python
@dataclass
class SecurityRisk:
    assessment_questions: List[str]  # ❌ 旧格式：字符串列表
```

新格式需要：
```python
assessment_questions: List[Dict]  # ✅ 新格式：字典列表
```

#### 2. 问题加载逻辑需要更新
当前代码：
```python
# 第47行：直接用**risk解包，假设questions是字符串列表
SecurityRisk(**risk)
```

新格式中questions是字典，包含question、question_zh、answer_options。

#### 3. 答案选项未被使用
新格式中每个问题都有answer_options，但代码还在使用硬编码的answer_options.py。

### 需要修改的文件

#### 1. `core/knowledge_base.py` ⭐⭐⭐ 重要
**修改内容：**
- 更新SecurityRisk数据类，支持新的问题格式
- 修改_load_knowledge()方法，正确解析v2格式
- 添加get_question_details()方法，返回问题的完整信息

#### 2. `core/assessment.py` ⭐⭐⭐ 重要
**修改内容：**
- 修改get_next_question()，返回question_zh和answer_options
- 确保返回的问题包含所有必要信息

#### 3. `cli/interactive.py` ⭐⭐ 中等
**修改内容：**
- 使用配置文件中的answer_options，而不是answer_options.py
- 显示question_zh（如果语言是中文）

#### 4. `core/answer_options.py` ⭐ 可选
**修改内容：**
- 可以删除或标记为deprecated
- 或者保留作为fallback（如果配置文件中没有answer_options）

### 修改优先级

**Phase 1: 格式统一（必需）**
1. 将extended_risks_v2.yaml转换为JSON
2. 统一所有v2配置文件为JSON格式

**Phase 2: 数据结构更新（必需）**
1. 更新SecurityRisk数据类
2. 创建新的Question数据类

**Phase 3: 加载逻辑更新（必需）**
1. 修改knowledge_base.py的加载逻辑
2. 修改assessment.py的问题获取逻辑

**Phase 4: UI更新（必需）**
1. 修改interactive.py使用新的答案选项
2. 测试中英文显示

**Phase 5: 清理（可选）**
1. 删除旧的配置文件
2. 删除或重构answer_options.py
3. 更新文档

## 建议的新数据结构

```python
@dataclass
class AnswerOption:
    \"\"\"答案选项\"\"\"
    value: str
    label: str
    label_zh: str
    description: str = ""
    description_zh: str = ""
    score_impact: float = 0.0

@dataclass
class AssessmentQuestion:
    \"\"\"评估问题\"\"\"
    question: str
    question_zh: str
    answer_options: List[AnswerOption]

@dataclass
class SecurityRisk:
    \"\"\"安全风险\"\"\"
    id: str
    name: str
    name_zh: str
    severity: str
    description: str
    description_zh: str
    examples: List[str]
    impact: List[str]
    mitigation: List[str]
    assessment_questions: List[AssessmentQuestion]  # ✅ 新格式
    category: str = None
```

## 实施步骤

### Step 1: 格式统一（5分钟）
```bash
# 转换YAML为JSON
python convert_yaml_to_json.py
```

### Step 2: 更新数据类（10分钟）
- 创建AnswerOption和AssessmentQuestion类
- 更新SecurityRisk类

### Step 3: 更新加载逻辑（20分钟）
- 修改knowledge_base.py
- 添加解析v2格式的逻辑

### Step 4: 更新UI（15分钟）
- 修改interactive.py
- 使用配置文件中的答案选项

### Step 5: 测试（10分钟）
- 测试加载
- 测试显示
- 测试评分

**总计：约60分钟**

## 兼容性策略

### 方案A：完全切换（推荐）
- 只支持v2格式
- 删除旧配置文件
- 代码简洁

### 方案B：向后兼容
- 同时支持v1和v2格式
- 保留旧配置文件
- 代码复杂

**推荐方案A**，因为：
1. v2格式已经完整覆盖所有问题
2. 没有用户在使用旧格式
3. 代码更简洁易维护

## 下一步

您希望我：
1. ✅ 先统一格式（YAML转JSON）
2. ✅ 然后修改代码适配v2格式
3. ✅ 测试验证

还是您有其他建议？
