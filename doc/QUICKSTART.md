# 快速开始指南

## 安装

1. 克隆或下载项目到本地

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. （可选）配置智谱AI API密钥以启用AI分析：
```bash
# Windows
set ZHIPUAI_API_KEY=your-api-key-here

# Linux/Mac
export ZHIPUAI_API_KEY=your-api-key-here
```

获取API密钥: https://open.bigmodel.cn/

## 启动CLI

```bash
python -m cli.main
```

或指定语言：
```bash
python -m cli.main --lang zh  # 中文（默认）
python -m cli.main --lang en  # English
```

## 使用示例

### 1. 开始完整评估

```
> start
```

系统会引导你完成：
- 选择评估模式（综合/OWASP/AI Agent）
- 逐个风险进行问答评估
- 自动生成评估报告

### 2. 查看风险列表

```
> risks
```

显示所有OWASP LLM Top 10和AI Agent Top 10风险。

### 3. 搜索特定风险

```
> search 注入
> search injection
```

### 4. 生成报告

评估完成后，可选择生成：
- Markdown报告（适合文档）
- HTML报告（可视化仪表板）
- JSON报告（数据集成）

报告保存在 `reports_output/` 目录。

## 命令列表

| 命令 | 说明 |
|------|------|
| `start` | 开始安全评估 |
| `quick` | 快速检查模式（开发中） |
| `risks` | 查看风险列表 |
| `search <keyword>` | 搜索风险 |
| `help` | 显示帮助 |
| `exit` | 退出程序 |

## 评估模式

### 1. 综合评估
评估所有20个风险项（OWASP LLM Top 10 + AI Agent Top 10）

### 2. OWASP LLM Top 10
仅评估OWASP定义的LLM安全风险

### 3. AI Agent专项
仅评估AI Agent特定的安全风险

## 评分说明

- **80-100分**: 安全态势良好
- **60-79分**: 安全态势中等，需要改进
- **40-59分**: 安全态势较弱，存在明显风险
- **0-39分**: 安全态势危急，需要立即处理

## 报告示例

### Markdown报告
```markdown
# AI Agent 安全评估报告

## 执行摘要
- 评估风险数: 20
- 平均安全分数: 65/100
- 整体安全态势: 中等

## 详细评估结果
...
```

### HTML报告
交互式可视化仪表板，包含：
- 风险分布图表
- 彩色严重程度标记
- 详细问答记录
- AI分析结果

### JSON报告
结构化数据，便于集成到其他系统：
```json
{
  "timestamp": "2026-03-04T...",
  "summary": {...},
  "assessments": {...}
}
```

## 常见问题

### Q: 没有API密钥可以使用吗？
A: 可以！不设置API密钥时，系统会使用规则引擎进行评估，只是缺少AI智能分析功能。

### Q: 评估需要多长时间？
A: 完整评估约需15-30分钟，取决于回答详细程度。

### Q: 可以中途退出吗？
A: 可以按Ctrl+C中断，但当前评估进度不会保存。

### Q: 报告可以自定义吗？
A: 当前版本提供标准模板，未来版本将支持自定义。

## 下一步

- 查看生成的报告
- 根据建议优先级实施改进
- 定期重新评估（建议每季度一次）
- 考虑专业安全团队深度审计
