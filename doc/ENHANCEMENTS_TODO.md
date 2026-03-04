# 问题解读和提示 - 待完成

## 当前状态

### 已完成 ✅
1. 配置文件完全分离（knowledge/zh/ 和 knowledge/en/）
2. 数据模型支持 explanation 和 hints 字段
3. 代码已修改为从配置文件读取 explanation 和 hints

### 未完成 ❌
1. 配置文件中还没有 explanation 和 hints 数据
2. 需要为所有135个问题添加英文的问题解读和提示

## 临时方案

**当前行为：**
- 如果配置文件中有 explanation，就显示
- 如果配置文件中有 hints，就显示
- 如果没有，就不显示（不会报错）

这意味着：
- 中文模式：不显示问题解读和提示（因为配置文件中没有）
- 英文模式：不显示问题解读和提示（因为配置文件中没有）

## 下一步工作

### 方案1：手动添加（推荐）

为每个问题手动添加 explanation 和 hints：

```json
{
  "question": "Do you validate and sanitize all user inputs?",
  "explanation": "This question assesses whether you validate and sanitize user inputs to prevent malicious inputs from overriding system prompts.",
  "hints": [
    "Consider validation scope: Do you cover all input sources?",
    "Consider validation methods: Use whitelist or blacklist?",
    "Consider special character handling"
  ],
  "answer_options": [...]
}
```

**工作量：**
- 135个问题 × 2种语言 = 270个问题解读
- 每个问题约需5-10分钟
- 总计：约20-40小时

### 方案2：使用AI辅助（快速）

使用LLM批量生成英文的问题解读和提示：

1. 提取所有中文问题解读（从 QuestionEnhancer）
2. 使用LLM翻译成英文
3. 人工审校
4. 批量添加到配置文件

**工作量：**
- AI翻译：1-2小时
- 人工审校：5-10小时
- 总计：约6-12小时

### 方案3：分阶段实施（实用）

先为最重要的问题添加解读和提示：

**阶段1：OWASP LLM Top 10（40个问题）**
- 优先级最高
- 约需8-16小时

**阶段2：AI Agent Top 10（40个问题）**
- 优先级中等
- 约需8-16小时

**阶段3：Extended Risks（55个问题）**
- 优先级较低
- 约需11-22小时

## 当前QuestionEnhancer的数据

QuestionEnhancer 中有部分中文问题的解读和提示，但：
1. 只有中文版本
2. 硬编码在代码中
3. 不完整（可能只有部分问题）

**建议：**
1. 将 QuestionEnhancer 中的中文数据提取出来
2. 添加到 knowledge/zh/ 配置文件中
3. 使用AI翻译成英文
4. 添加到 knowledge/en/ 配置文件中

## 示例脚本

我已经创建了 `add_enhancements.py` 脚本，可以批量添加问题解读和提示。

使用方法：
1. 在脚本中定义 ZH_ENHANCEMENTS 和 EN_ENHANCEMENTS
2. 运行脚本：`python add_enhancements.py`
3. 配置文件会自动更新

## 建议的实施顺序

1. **立即：** 从 QuestionEnhancer 提取中文数据 → 添加到 knowledge/zh/
2. **短期：** 使用AI翻译 → 添加到 knowledge/en/
3. **中期：** 人工审校和完善
4. **长期：** 为所有135个问题添加完整的解读和提示

## 当前用户体验

**中文模式：**
- ✅ 问题显示正确
- ✅ 答案选项显示正确
- ❌ 没有问题解读
- ❌ 没有提示

**英文模式：**
- ✅ 问题显示正确
- ✅ 答案选项显示正确
- ❌ 没有问题解读
- ❌ 没有提示

## 总结

当前系统已经支持从配置文件读取问题解读和提示，但配置文件中还没有这些数据。

**最快的解决方案：**
1. 运行脚本提取 QuestionEnhancer 的中文数据
2. 使用AI翻译成英文
3. 批量添加到配置文件

**预计时间：** 2-4小时（使用AI辅助）

**是否需要我帮你实施？**
