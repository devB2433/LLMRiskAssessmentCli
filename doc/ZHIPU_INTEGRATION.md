# 智谱AI (ZHIPU) 集成说明

## 概述

本项目已集成智谱AI的GLM-4-Plus模型，用于提供智能安全分析和建议。

## 获取API密钥

1. 访问智谱AI开放平台: https://open.bigmodel.cn/
2. 注册/登录账号
3. 进入控制台，创建API密钥
4. 复制API密钥

## 配置

### 方法1: 环境变量（推荐）

**Windows:**
```bash
set ZHIPUAI_API_KEY=your-api-key-here
```

**Linux/Mac:**
```bash
export ZHIPUAI_API_KEY=your-api-key-here
```

### 方法2: .env文件

创建`.env`文件（参考`.env.example`）:
```
ZHIPUAI_API_KEY=your-api-key-here
```

## 使用的模型

- **模型名称**: GLM-4-Plus
- **特点**:
  - 强大的中文理解能力
  - 专业的安全分析能力
  - 高质量的建议生成
  - 支持长文本处理

## API调用说明

### 风险分析
```python
from core import LLMClient

client = LLMClient()
analysis = client.analyze_risk(
    risk_context={...},
    user_answers={...},
    language='zh'
)
```

### 生成建议
```python
recommendations = client.generate_recommendations(
    assessment_results={...},
    language='zh'
)
```

### 漏洞解释
```python
explanation = client.explain_vulnerability(
    vulnerability={...},
    context="...",
    language='zh'
)
```

## 费用说明

智谱AI采用按量计费模式：
- GLM-4-Plus: 约 ¥0.05/千tokens（输入）+ ¥0.05/千tokens（输出）
- 新用户通常有免费额度
- 详细价格: https://open.bigmodel.cn/pricing

## 无API密钥使用

如果不配置API密钥，系统仍可正常运行：
- ✅ 完整的评估问答流程
- ✅ 基于规则的风险评分
- ✅ 报告生成
- ❌ AI智能分析（需要API密钥）

## 常见问题

### Q: API密钥无效？
A: 检查：
1. 密钥是否正确复制（无多余空格）
2. 账户是否有可用额度
3. 网络连接是否正常

### Q: 调用失败？
A: 可能原因：
1. 网络问题（需要能访问智谱AI服务）
2. 额度不足
3. 请求频率过高（有限流）

### Q: 响应慢？
A: GLM-4-Plus是大模型，响应时间通常在2-10秒，属于正常范围。

## 技术细节

### API客户端实现

位置: `core/llm_client.py`

```python
from zhipuai import ZhipuAI

class LLMClient:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('ZHIPUAI_API_KEY')
        self.client = ZhipuAI(api_key=self.api_key)
        self.model = "glm-4-plus"
```

### 调用示例

```python
response = self.client.chat.completions.create(
    model=self.model,
    messages=[{"role": "user", "content": prompt}],
    max_tokens=2000,
    temperature=0.7
)
result = response.choices[0].message.content
```

## 与Claude API的对比

| 特性 | 智谱AI GLM-4-Plus | Claude Sonnet 4.6 |
|------|------------------|-------------------|
| 中文能力 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| 安全分析 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| 价格 | 较低 | 较高 |
| 国内访问 | 直接访问 | 需要特殊网络 |
| 响应速度 | 快 | 快 |

## 迁移说明

如果需要切换回Claude或其他LLM：

1. 修改 `core/llm_client.py`
2. 更新 `requirements.txt`
3. 修改环境变量名称
4. 调整API调用格式

项目采用模块化设计，LLM客户端可以轻松替换。

## 支持

- 智谱AI文档: https://open.bigmodel.cn/dev/api
- 智谱AI SDK: https://github.com/zhipuai/zhipuai-sdk-python
- 本项目Issues: 提交到项目仓库
