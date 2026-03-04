# 语言选择功能说明

## 启动方式

### 方式1：交互式选择（推荐）

直接运行程序，会自动弹出语言选择界面：

```bash
python -m cli.main
```

或

```bash
python cli/main.py
```

**界面效果：**
```
Please select your language / 请选择语言:
  > 🇨🇳 中文 (Chinese)
    🇺🇸 English
(使用方向键移动，回车确认 / Use arrow keys, Enter to confirm)
```

### 方式2：命令行参数

如果你已经知道要使用哪种语言，可以通过命令行参数直接指定：

```bash
# 使用中文
python -m cli.main --lang zh

# 使用英文
python -m cli.main --lang en
```

## 功能说明

### 交互式选择
- 启动时自动显示语言选择界面
- 使用方向键（↑↓）移动选项
- 按回车键确认选择
- 支持中英文双语提示

### 命令行参数
- 适合脚本化使用
- 跳过交互式选择，直接启动
- 参数：`--lang zh` 或 `--lang en`

## 语言选择后的效果

### 选择中文后
- 所有风险名称显示中文
- 所有问题显示中文
- 所有答案选项显示中文
- UI界面显示中文

### 选择英文后
- 所有风险名称显示英文
- 所有问题显示英文
- 所有答案选项显示英文
- UI界面显示英文

## 技术实现

```python
def select_language() -> str:
    """让用户选择语言"""
    choices = [
        Choice(title="🇨🇳 中文 (Chinese)", value="zh"),
        Choice(title="🇺🇸 English", value="en")
    ]

    result = InteractiveSelector.select_one(
        message="Please select your language / 请选择语言:",
        choices=[c.title for c in choices],
        instruction="(使用方向键移动，回车确认 / Use arrow keys, Enter to confirm)"
    )

    return value  # 返回 'zh' 或 'en'
```

## 数据加载流程

```
用户启动程序
    ↓
显示语言选择界面
    ↓
用户选择语言 (zh/en)
    ↓
KnowledgeBase(language=selected_language)
    ↓
加载对应语言的数据到内存
    ↓
开始评估（所有内容都是选定的语言）
```

## 示例

### 完整启动流程

```bash
$ python -m cli.main

Please select your language / 请选择语言:
  > 🇨🇳 中文 (Chinese)
    🇺🇸 English
(使用方向键移动，回车确认 / Use arrow keys, Enter to confirm)

[用户选择中文]

# 🛡️ LLM Security Consultant

AI Agent 安全咨询平台

**功能特性:**
- 🔍 交互式安全评估
- 📊 OWASP LLM Top 10 + AI Agent Top 10
...
```

## 注意事项

1. **语言选择是一次性的**
   - 程序启动时选择语言
   - 运行过程中不能更改语言
   - 如需切换语言，请重新启动程序

2. **默认语言**
   - 如果用户取消选择，默认使用中文
   - 命令行参数未指定时，显示交互式选择

3. **数据完整性**
   - 所有135个问题都支持中英文
   - 无论选择哪种语言，功能完全一致

## 常见问题

### Q: 如何跳过语言选择？
A: 使用命令行参数：`python -m cli.main --lang zh`

### Q: 可以在运行中切换语言吗？
A: 不可以。语言在启动时确定，运行中不可更改。如需切换，请重新启动程序。

### Q: 如果我按Ctrl+C取消选择会怎样？
A: 程序会使用默认语言（中文）继续运行。

### Q: 语言选择会影响数据吗？
A: 不会。配置文件包含完整的中英文数据，只是显示时使用选定的语言。
