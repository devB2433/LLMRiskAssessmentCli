# Web版本架构设计

## 概述

Web版本将在CLI版本的基础上，提供浏览器访问的可视化界面。

## 技术栈

### 后端
- **框架**: FastAPI
- **数据库**: SQLite (开发) / PostgreSQL (生产)
- **认证**: JWT
- **API文档**: OpenAPI/Swagger

### 前端
- **框架**: React + TypeScript
- **UI库**: Ant Design / Material-UI
- **状态管理**: Redux Toolkit / Zustand
- **图表**: Chart.js / Recharts
- **HTTP客户端**: Axios

## 架构设计

```
┌─────────────────────────────────────────┐
│           Frontend (React)              │
│  ┌─────────────────────────────────┐   │
│  │  Dashboard  │  Assessment  │ ... │   │
│  └─────────────────────────────────┘   │
└──────────────┬──────────────────────────┘
               │ REST API
┌──────────────┴──────────────────────────┐
│         Backend (FastAPI)               │
│  ┌─────────────────────────────────┐   │
│  │  API Routes  │  Auth  │  Jobs   │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │     Core Business Logic         │   │
│  │  (复用CLI的core模块)             │   │
│  └─────────────────────────────────┘   │
└──────────────┬──────────────────────────┘
               │
┌──────────────┴──────────────────────────┐
│          Database (SQLite/PG)           │
│  - Users                                │
│  - Assessments                          │
│  - Reports                              │
└─────────────────────────────────────────┘
```

## API设计

### 认证
- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/refresh` - 刷新token

### 评估
- `GET /api/assessments` - 获取评估列表
- `POST /api/assessments` - 创建新评估
- `GET /api/assessments/{id}` - 获取评估详情
- `PUT /api/assessments/{id}` - 更新评估
- `DELETE /api/assessments/{id}` - 删除评估

### 风险知识库
- `GET /api/risks` - 获取风险列表
- `GET /api/risks/{id}` - 获取风险详情
- `GET /api/risks/search?q=keyword` - 搜索风险

### 报告
- `GET /api/reports/{assessment_id}` - 获取报告
- `GET /api/reports/{assessment_id}/download?format=pdf` - 下载报告

### LLM分析
- `POST /api/analyze` - 请求AI分析
- `GET /api/analyze/{job_id}` - 获取分析结果（异步）

## 数据模型

### User
```python
{
  "id": "uuid",
  "email": "string",
  "name": "string",
  "role": "consultant|user",
  "created_at": "datetime"
}
```

### Assessment
```python
{
  "id": "uuid",
  "user_id": "uuid",
  "mode": "comprehensive|owasp|agent",
  "status": "in_progress|completed",
  "language": "zh|en",
  "created_at": "datetime",
  "updated_at": "datetime",
  "results": "json"
}
```

### AssessmentAnswer
```python
{
  "id": "uuid",
  "assessment_id": "uuid",
  "risk_id": "string",
  "question": "string",
  "answer": "string",
  "timestamp": "datetime"
}
```

## 前端页面

### 1. 登录/注册页
- 用户认证
- 角色选择（咨询人员/普通用户）

### 2. 仪表板
- 评估历史
- 安全趋势图表
- 快速操作入口

### 3. 评估向导
- 步骤式问答界面
- 进度条显示
- 实时保存

### 4. 报告查看
- 可视化风险分布
- 交互式图表
- 导出功能（PDF/Markdown/JSON）

### 5. 风险知识库
- 搜索和筛选
- 详细说明
- 最佳实践

### 6. 设置
- 用户信息
- API密钥配置
- 语言偏好

## 部署方案

### 开发环境
```bash
# 后端
cd web/backend
uvicorn main:app --reload

# 前端
cd web/frontend
npm start
```

### 生产环境
- **容器化**: Docker + Docker Compose
- **反向代理**: Nginx
- **HTTPS**: Let's Encrypt
- **监控**: Prometheus + Grafana

## 迁移路径

### 阶段1: 后端API（2周）
1. 搭建FastAPI项目结构
2. 实现认证系统
3. 封装core模块为API
4. 添加数据库持久化

### 阶段2: 前端界面（3周）
1. React项目初始化
2. 实现核心页面
3. 集成API
4. 优化用户体验

### 阶段3: 部署上线（1周）
1. Docker化
2. CI/CD配置
3. 性能优化
4. 安全加固

## 复用CLI代码

Web版本将最大化复用CLI的核心逻辑：

```python
# web/backend/api/assessment.py
from core import KnowledgeBase, AssessmentEngine, LLMClient

@app.post("/api/assessments")
async def create_assessment(request: AssessmentRequest):
    kb = KnowledgeBase()
    llm = LLMClient()
    engine = AssessmentEngine(kb, llm, request.language)
    # ... 复用核心逻辑
```

## 下一步

1. 确认Web版本需求和优先级
2. 选择前端UI库
3. 开始后端API开发
4. 设计前端原型

---

**注意**: 当前CLI版本已完全可用，Web版本可根据实际需求逐步开发。
