"""
LLM Security Consultant - 启动脚本

直接启动方式，避免模块导入问题
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 设置编码
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stderr.reconfigure(encoding='utf-8')
        except Exception:
            pass

# 加载环境变量
from dotenv import load_dotenv
env_path = project_root / '.env'
if env_path.exists():
    load_dotenv(env_path)

# 导入并运行CLI
from cli.interactive import InteractiveCLI
from core.interactive_selector import InteractiveSelector


def select_language() -> str:
    """让用户选择语言"""
    from questionary import Choice

    choices = [
        Choice(title="🇨🇳 中文 (Chinese)", value="zh"),
        Choice(title="🇺🇸 English", value="en")
    ]

    result = InteractiveSelector.select_one(
        message="Please select your language / 请选择语言:",
        choices=[c.title for c in choices],
        instruction="(使用方向键移动，回车确认 / Use arrow keys, Enter to confirm)"
    )

    # 根据选择的标题返回对应的值
    for choice in choices:
        if choice.title == result:
            return choice.value

    return 'zh'  # 默认中文


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(
        description='LLM Security Consultant - AI Agent安全咨询平台'
    )
    parser.add_argument(
        '--lang',
        choices=['zh', 'en'],
        default=None,  # 改为None，如果没有指定则交互式选择
        help='Language (zh=中文, en=English)'
    )
    parser.add_argument(
        '--config',
        type=str,
        help='配置文件路径 (YAML/JSON)'
    )
    parser.add_argument(
        '--custom-risks',
        type=str,
        help='自定义风险文件路径 (YAML/JSON)'
    )
    parser.add_argument(
        '--create-config',
        action='store_true',
        help='创建默认配置文件'
    )
    parser.add_argument(
        '--create-risk-template',
        action='store_true',
        help='创建自定义风险模板'
    )

    args = parser.parse_args()

    # 创建配置文件
    if args.create_config:
        from core import ConfigManager
        output_file = Path('config.yaml')
        ConfigManager.create_default_config(output_file)
        print(f"✓ 配置文件已创建: {output_file}")
        return

    # 创建风险模板
    if args.create_risk_template:
        from core import CustomRiskLoader
        output_file = Path('custom_risks.yaml')
        CustomRiskLoader.create_template(output_file)
        print(f"✓ 自定义风险模板已创建: {output_file}")
        return

    # 如果没有通过命令行指定语言，则交互式选择
    if args.lang is None:
        language = select_language()
    else:
        language = args.lang

    # 加载配置
    config = None
    if args.config:
        from core import ConfigManager
        config_path = Path(args.config)
        if config_path.exists():
            config = ConfigManager(config_path)
            print(f"✓ 已加载配置: {config_path}")
        else:
            print(f"⚠ 配置文件不存在: {config_path}")

    # 启动CLI
    cli = InteractiveCLI(language=language, config=config)

    # 加载自定义风险
    if args.custom_risks:
        custom_path = Path(args.custom_risks)
        if custom_path.exists():
            cli.kb.load_custom_risks(custom_path)
            print(f"✓ 已加载自定义风险: {custom_path}")
            print(f"  新增 {len(cli.kb.custom_risks)} 个自定义风险")
        else:
            print(f"⚠ 自定义风险文件不存在: {custom_path}")

    try:
        cli.run()
    except KeyboardInterrupt:
        print("\n\n退出程序...")
        sys.exit(0)

if __name__ == '__main__':
    main()
