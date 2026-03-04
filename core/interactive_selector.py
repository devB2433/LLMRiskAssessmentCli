"""Interactive selector with keyboard navigation (like Claude CLI)."""

import questionary
from questionary import Style
from typing import List, Dict, Any, Optional


class InteractiveSelector:
    """Provides Claude CLI-style interactive selection."""

    # 自定义样式（类似Claude CLI）
    CUSTOM_STYLE = Style([
        ('qmark', 'fg:#5f87ff bold'),           # 问号
        ('question', 'bold'),                    # 问题文本
        ('answer', 'fg:#00ff00 bold'),          # 选中的答案
        ('pointer', 'fg:#00ff00 bold'),         # 指针 >
        ('highlighted', 'fg:#00ff00 bold'),     # 高亮项
        ('selected', 'fg:#00ff00'),             # 已选中项（多选）
        ('separator', 'fg:#6c6c6c'),            # 分隔符
        ('instruction', 'fg:#858585'),          # 说明文字
        ('text', ''),                            # 普通文本
        ('disabled', 'fg:#858585 italic')       # 禁用项
    ])

    @staticmethod
    def select_one(
        message: str,
        choices: List[str],
        instruction: str = None,
        default: str = None
    ) -> Optional[str]:
        """
        单选：使用方向键移动，回车确认

        Args:
            message: 问题文本
            choices: 选项列表
            instruction: 说明文字
            default: 默认选项

        Returns:
            选中的选项，或None（如果取消）
        """
        if instruction is None:
            instruction = "(使用方向键移动，回车确认)"

        try:
            result = questionary.select(
                message=message,
                choices=choices,
                instruction=instruction,
                default=default,
                style=InteractiveSelector.CUSTOM_STYLE,
                use_arrow_keys=True
            ).ask()
            return result
        except KeyboardInterrupt:
            return None

    @staticmethod
    def select_multiple(
        message: str,
        choices: List[str],
        instruction: str = None,
        default: List[str] = None
    ) -> Optional[List[str]]:
        """
        多选：使用方向键移动，空格勾选/取消，回车确认

        Args:
            message: 问题文本
            choices: 选项列表
            instruction: 说明文字
            default: 默认选中的选项

        Returns:
            选中的选项列表，或None（如果取消）
        """
        if instruction is None:
            instruction = "(方向键移动，空格勾选，回车确认)"

        try:
            result = questionary.checkbox(
                message=message,
                choices=choices,
                instruction=instruction,
                default=default,
                style=InteractiveSelector.CUSTOM_STYLE,
                use_arrow_keys=True
            ).ask()
            return result if result else []
        except KeyboardInterrupt:
            return None

    @staticmethod
    def select_with_description(
        message: str,
        choices: List[Dict[str, str]],
        instruction: str = None
    ) -> Optional[str]:
        """
        带描述的单选

        Args:
            message: 问题文本
            choices: 选项列表，格式: [{'name': '显示名', 'value': '值', 'description': '描述'}]
            instruction: 说明文字

        Returns:
            选中选项的value
        """
        if instruction is None:
            instruction = "(使用方向键移动，回车确认)"

        # 转换为questionary的Choice格式
        from questionary import Choice

        formatted_choices = []
        for choice in choices:
            if isinstance(choice, dict):
                formatted_choices.append(
                    Choice(
                        title=choice.get('name', choice.get('value')),
                        value=choice.get('value'),
                        description=choice.get('description', '')
                    )
                )
            else:
                formatted_choices.append(choice)

        try:
            result = questionary.select(
                message=message,
                choices=formatted_choices,
                instruction=instruction,
                style=InteractiveSelector.CUSTOM_STYLE,
                use_arrow_keys=True
            ).ask()
            return result
        except KeyboardInterrupt:
            return None

    @staticmethod
    def confirm(
        message: str,
        default: bool = False,
        auto_enter: bool = True
    ) -> bool:
        """
        确认对话框

        Args:
            message: 问题文本
            default: 默认值
            auto_enter: 是否自动回车（True时按y/n即可，False需要回车）

        Returns:
            True/False
        """
        try:
            result = questionary.confirm(
                message=message,
                default=default,
                auto_enter=auto_enter,
                style=InteractiveSelector.CUSTOM_STYLE
            ).ask()
            return result if result is not None else False
        except KeyboardInterrupt:
            return False

    @staticmethod
    def text_input(
        message: str,
        default: str = "",
        multiline: bool = False
    ) -> Optional[str]:
        """
        文本输入

        Args:
            message: 问题文本
            default: 默认值
            multiline: 是否多行输入

        Returns:
            输入的文本
        """
        try:
            result = questionary.text(
                message=message,
                default=default,
                multiline=multiline,
                style=InteractiveSelector.CUSTOM_STYLE
            ).ask()
            return result
        except KeyboardInterrupt:
            return None

    @staticmethod
    def select_categories(
        categories: List[Dict[str, Any]],
        language: str = 'zh'
    ) -> Optional[List[str]]:
        """
        选择风险类别（多选）

        Args:
            categories: 类别列表
            language: 语言

        Returns:
            选中的类别ID列表
        """
        if language == 'zh':
            message = "请选择要评估的风险类别"
            instruction = "(方向键移动，空格勾选，回车确认，a全选)"
        else:
            message = "Select risk categories to assess"
            instruction = "(↑↓ move, space select, enter confirm, a select all)"

        # 构建选项
        from questionary import Choice
        choices = []
        for cat in categories:
            name = f"{cat['label']} - {cat.get('description', '')}"
            choices.append(
                Choice(
                    title=name,
                    value=cat['id'],
                    checked=False
                )
            )

        try:
            result = questionary.checkbox(
                message=message,
                choices=choices,
                instruction=instruction,
                style=InteractiveSelector.CUSTOM_STYLE,
                use_arrow_keys=True
            ).ask()
            return result if result else []
        except KeyboardInterrupt:
            return None

    @staticmethod
    def select_answer_option(
        question: str,
        options: List[Dict[str, str]],
        language: str = 'zh'
    ) -> Optional[str]:
        """
        选择答案选项（单选）

        Args:
            question: 问题文本
            options: 选项列表 [{'label': '显示', 'value': '值'}]
            language: 语言

        Returns:
            选中的选项值
        """
        if language == 'zh':
            instruction = "(方向键移动，回车确认，Ctrl+C退出)"
        else:
            instruction = "(↑↓ move, enter confirm, Ctrl+C to exit)"

        from questionary import Choice
        choices = []
        for opt in options:
            choices.append(
                Choice(
                    title=opt['label'],
                    value=opt['value']
                )
            )

        try:
            result = questionary.select(
                message=question,
                choices=choices,
                instruction=instruction,
                style=InteractiveSelector.CUSTOM_STYLE,
                use_arrow_keys=True
            ).ask()

            # 如果选择了"自定义输入"，提示输入
            if result == 'custom':
                custom_msg = "请输入自定义答案:" if language == 'zh' else "Enter custom answer:"
                custom_result = InteractiveSelector.text_input(custom_msg)
                return custom_result if custom_result else result

            return result
        except KeyboardInterrupt:
            return None

    @staticmethod
    def select_preset(
        presets: Dict[str, List[str]],
        language: str = 'zh'
    ) -> Optional[str]:
        """
        选择预设模板

        Args:
            presets: 预设字典 {name: [categories]}
            language: 语言

        Returns:
            选中的预设名称
        """
        preset_descriptions = {
            'quick': ('快速评估', 'Quick Assessment - OWASP + Agent'),
            'comprehensive': ('全面评估', 'Comprehensive - All categories'),
            'core': ('核心风险', 'Core Risks - Essential security'),
            'compliance': ('合规重点', 'Compliance Focus'),
            'technical': ('技术重点', 'Technical Focus'),
            'custom': ('自定义选择', 'Custom Selection')
        }

        if language == 'zh':
            message = "选择评估模板"
            instruction = "(方向键移动，回车确认)"
        else:
            message = "Select assessment template"
            instruction = "(↑↓ move, enter confirm)"

        from questionary import Choice
        choices = []
        for preset_name in presets.keys():
            desc = preset_descriptions.get(preset_name, (preset_name, preset_name))
            label = desc[0] if language == 'zh' else desc[1]
            choices.append(
                Choice(
                    title=f"{label} ({len(presets[preset_name])}个类别)",
                    value=preset_name
                )
            )

        # 添加自定义选择选项
        custom_label = "自定义选择..." if language == 'zh' else "Custom selection..."
        choices.append(Choice(title=custom_label, value='custom'))

        try:
            result = questionary.select(
                message=message,
                choices=choices,
                instruction=instruction,
                style=InteractiveSelector.CUSTOM_STYLE,
                use_arrow_keys=True
            ).ask()
            return result
        except KeyboardInterrupt:
            return None
