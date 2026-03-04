# 中英文数据与控制分离设计方案

## 当前问题

当前实现中，中英文数据混在一起，代码中到处都是语言判断：

```python
risk_name = risk.name_zh if self.language == 'zh' else risk.name
question_text = q.question_zh if self.language == 'zh' else q.question
```

这导致：
- 代码冗余，可读性差
- 数据加载效率低（加载了不需要的语言数据）
- 维护困难，容易遗漏

## 设计方案

### 1. 数据模型改造

修改数据模型，使其只包含单一语言的数据：

```python
@dataclass
class SecurityRisk:
    id: str
    name: str  # 不再区分name/name_zh
    severity: str
    description: str  # 不再区分description/description_zh
    examples: List[str]
    impact: List[str]
    mitigation: List[str]
    assessment_questions: List[AssessmentQuestion]
    category: str = "general"
    enabled: bool = True

@dataclass
class AssessmentQuestion:
    question: str  # 不再区分question/question_zh
    answer_options: List[AnswerOption]

@dataclass
class AnswerOption:
    value: str
    label: str  # 不再区分label/label_zh
    score_impact: float
    description: str = ""  # 不再区分description/description_zh
```

### 2. 配置文件加载策略

在KnowledgeBase加载时，根据语言选择对应字段：

```python
class KnowledgeBase:
    def __init__(self, language: str = 'zh'):
        self.language = language
        self._load_risks()

    def _load_risks(self):
        # 加载JSON数据
        data = json.load(...)

        # 根据语言提取对应字段
        for risk_data in data['risks']:
            risk = SecurityRisk(
                id=risk_data['id'],
                name=risk_data['name_zh'] if self.language == 'zh' else risk_data['name'],
                description=risk_data['description_zh'] if self.language == 'zh' else risk_data['description'],
                # ... 其他字段
            )
```

### 3. 业务逻辑简化

业务代码不再需要语言判断：

```python
# 之前
risk_name = risk.name_zh if self.language == 'zh' else risk.name

# 之后
risk_name = risk.name  # 已经是正确的语言了
```

### 4. 启动流程

```python
# main.py
def main():
    # 1. 用户选择语言
    language = select_language()  # 'zh' or 'en'

    # 2. 初始化系统（只加载选定语言的数据）
    kb = KnowledgeBase(language=language)
    engine = AssessmentEngine(kb, language=language)
    cli = InteractiveCLI(language=language)

    # 3. 开始评估
    cli.run()
```

## 实施步骤

### 阶段1：数据模型改造
1. 修改 `core/models.py` 中的数据类，移除语言后缀
2. 修改 `core/knowledge_base.py` 的加载逻辑，根据语言提取字段

### 阶段2：业务逻辑简化
1. 修改 `core/assessment.py`，移除所有语言判断
2. 修改 `cli/interactive.py`，移除所有语言判断
3. 修改其他模块的语言判断逻辑

### 阶段3：UI改进
1. 在启动时添加语言选择界面
2. 确保所有UI文本也根据语言加载

## 优势

1. **代码简洁**：不再需要到处写语言判断
2. **性能提升**：只加载需要的语言数据
3. **易于维护**：语言相关逻辑集中在加载层
4. **易于扩展**：添加新语言只需修改加载逻辑

## 注意事项

1. 配置文件仍保持双语格式（向后兼容）
2. 语言选择在启动时确定，运行中不可更改
3. 所有UI文本也需要根据语言加载

## 示例代码

### 语言选择界面

```python
def select_language() -> str:
    """让用户选择语言"""
    choices = [
        Choice(title="中文 (Chinese)", value="zh"),
        Choice(title="English", value="en")
    ]

    result = questionary.select(
        message="Please select your language / 请选择语言:",
        choices=choices
    ).ask()

    return result or 'zh'
```

### 加载逻辑示例

```python
def _extract_localized_field(data: dict, field: str, language: str) -> Any:
    """提取本地化字段"""
    if language == 'zh':
        return data.get(f"{field}_zh", data.get(field))
    else:
        return data.get(field, data.get(f"{field}_zh"))
```

## 时间估算

- 阶段1：2-3小时
- 阶段2：3-4小时
- 阶段3：1-2小时
- 测试：2小时

总计：8-11小时
