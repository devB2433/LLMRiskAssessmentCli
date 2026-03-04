# 如何启动程序

## 唯一启动入口

**start.py 是唯一的启动入口！**

## 启动方式

### 方式1：直接运行（推荐）

```bash
python start.py
```

这会显示语言选择界面：
```
Please select your language / 请选择语言:
  > 🇨🇳 中文 (Chinese)
    🇺🇸 English
(使用方向键移动，回车确认 / Use arrow keys, Enter to confirm)
```

### 方式2：指定语言启动

如果你已经知道要用哪种语言，可以跳过选择：

```bash
# 使用中文
python start.py --lang zh

# 使用英文
python start.py --lang en
```

## 其他选项

### 查看帮助

```bash
python start.py --help
```

### 使用配置文件

```bash
python start.py --config config.yaml
```

### 加载自定义风险

```bash
python start.py --custom-risks custom_risks.yaml
```

### 创建配置文件模板

```bash
python start.py --create-config
```

### 创建自定义风险模板

```bash
python start.py --create-risk-template
```

## 文件说明

### 启动文件
- **start.py** - 主启动脚本（唯一入口）
- cli/main.py - 模块入口（仅用于 `python -m cli.main`，会重定向到 start.py）

### 其他文件
- demo.py - 演示脚本
- generate_*.py - 配置文件生成脚本（开发用）

## 常见问题

### Q: 为什么有 cli/main.py？
A: 这是为了支持模块化运行（`python -m cli.main`），但它会重定向到 start.py。**推荐直接使用 start.py**。

### Q: 我应该用哪个文件启动？
A: **永远使用 start.py**

### Q: 如何快速启动中文版？
A: `python start.py --lang zh`

### Q: 如何快速启动英文版？
A: `python start.py --lang en`

## 完整示例

```bash
# 1. 基本启动（会提示选择语言）
python start.py

# 2. 中文启动
python start.py --lang zh

# 3. 英文启动
python start.py --lang en

# 4. 使用配置文件启动
python start.py --lang zh --config my_config.yaml

# 5. 加载自定义风险
python start.py --lang zh --custom-risks my_risks.yaml
```

## 项目结构

```
llmSecurityConsultant/
├── start.py              ← 主启动入口（用这个！）
├── cli/
│   ├── main.py          ← 模块入口（重定向到start.py）
│   └── interactive.py   ← 交互式CLI实现
├── core/                ← 核心功能模块
├── knowledge/           ← 知识库配置文件
└── doc/                 ← 文档
```

## 记住

**只用一个命令启动：`python start.py`**

就这么简单！
