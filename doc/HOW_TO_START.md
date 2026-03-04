# 🚀 启动指南

## 推荐启动方式

### 方式1: 使用start.py（推荐）

```bash
python start.py
```

这是最简单、最可靠的启动方式，避免了模块导入问题。

**选项:**
```bash
python start.py --lang zh  # 中文（默认）
python start.py --lang en  # English
```

### 方式2: 使用模块方式

```bash
python -m cli.main
```

注意：可能会看到一个无害的RuntimeWarning，可以忽略。

### 方式3: 在Windows CMD中运行

```cmd
cd C:\Data\projects\llmSecurityConsultant
python start.py
```

## 快速测试

```bash
# 1. 测试安装
python test_installation.py

# 2. 测试API（需要配置ZHIPUAI_API_KEY）
python test_api.py

# 3. 查看功能演示
python demo.py

# 4. 启动完整程序
python start.py
```

## 使用说明

启动后，你会看到欢迎界面和可用命令：

```
> start   # 开始安全评估
> risks   # 查看风险列表
> search  # 搜索风险
> help    # 显示帮助
> exit    # 退出程序
```

## 常见问题

### Q: 看到RuntimeWarning怎么办？
A: 这是Python模块系统的警告，不影响功能，可以忽略。使用`python start.py`可以避免。

### Q: 中文显示乱码？
A: 已修复编码问题。如果仍有问题，确保终端支持UTF-8。

### Q: API调用失败？
A: 检查.env文件中的ZHIPUAI_API_KEY是否正确配置。

### Q: 在Git Bash中无法输入？
A: 推荐使用Windows CMD或PowerShell运行交互式程序。

## 环境要求

- Python 3.8+
- Windows/Linux/Mac
- 已安装依赖：`pip install -r requirements.txt`
- （可选）智谱AI API密钥

## 下一步

1. 运行`python start.py`启动程序
2. 输入`start`开始安全评估
3. 按照提示回答问题
4. 查看生成的报告（在`reports_output/`目录）

---

**提示**: 首次使用建议先运行`python demo.py`查看功能演示！
