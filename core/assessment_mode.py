"""Assessment mode configuration."""

from enum import Enum
from dataclasses import dataclass


class AssessmentMode(Enum):
    """Assessment mode types."""
    COMPLETE = "complete"  # 完整模式：回答所有问题
    SMART = "smart"  # 智能模式：根据答案智能跳过


@dataclass
class AssessmentModeConfig:
    """Assessment mode configuration."""
    mode: AssessmentMode
    name: str
    name_zh: str
    description: str
    description_zh: str
    skip_behavior: str
    skip_behavior_zh: str


class AssessmentModeManager:
    """Manages assessment mode selection and behavior."""

    MODES = {
        AssessmentMode.COMPLETE: AssessmentModeConfig(
            mode=AssessmentMode.COMPLETE,
            name="Complete Mode",
            name_zh="完整模式",
            description="Answer all questions without skipping. Best for comprehensive assessment.",
            description_zh="回答所有问题，不跳过任何内容。适合全面深入的评估。",
            skip_behavior="Never ask to skip remaining questions",
            skip_behavior_zh="不会询问是否跳过剩余问题"
        ),
        AssessmentMode.SMART: AssessmentModeConfig(
            mode=AssessmentMode.SMART,
            name="Smart Mode",
            name_zh="智能模式",
            description="Intelligently skip questions based on your answers. Faster assessment.",
            description_zh="根据您的回答智能跳过相关问题。更快速的评估。",
            skip_behavior="Auto-skip when risk is clearly not applicable",
            skip_behavior_zh="当风险明显不适用时自动跳过"
        )
    }

    def __init__(self, language: str = 'zh'):
        self.language = language
        self.current_mode: AssessmentMode = AssessmentMode.COMPLETE

    def get_mode_choices(self):
        """Get mode choices for selection."""
        choices = []
        for mode_config in self.MODES.values():
            if self.language == 'zh':
                label = f"{mode_config.name_zh} - {mode_config.description_zh}"
                description = mode_config.skip_behavior_zh
            else:
                label = f"{mode_config.name} - {mode_config.description}"
                description = mode_config.skip_behavior

            choices.append({
                'id': mode_config.mode.value,
                'label': label,
                'description': description
            })
        return choices

    def set_mode(self, mode: AssessmentMode):
        """Set current assessment mode."""
        self.current_mode = mode

    def should_ask_skip(self, risk_answers: dict) -> bool:
        """
        Determine if should ask user to skip remaining questions.

        Args:
            risk_answers: Answers for current risk so far

        Returns:
            True if should ask, False if should auto-decide
        """
        if self.current_mode == AssessmentMode.COMPLETE:
            # 完整模式：永远不询问跳过
            return False

        elif self.current_mode == AssessmentMode.SMART:
            # 智能模式：根据答案判断
            return self._smart_should_ask(risk_answers)

        return False

    def _smart_should_ask(self, risk_answers: dict) -> bool:
        """
        Smart logic to determine if should ask to skip.

        Logic:
        - If first answer is "no" or "not_implemented", suggest skipping
        - If first answer is "unknown" or "skipped", don't ask
        - Otherwise, don't ask (continue normally)
        """
        if not risk_answers:
            return False

        # Get first answer
        first_answer = list(risk_answers.values())[0].lower()

        # Patterns that suggest risk is not applicable
        skip_patterns = [
            'no', 'not_implemented', 'never', 'none',
            '否', '未实施', '从不', '无'
        ]

        # Check if first answer suggests skipping
        for pattern in skip_patterns:
            if pattern in first_answer:
                return True

        return False

    def auto_skip_decision(self, risk_answers: dict) -> bool:
        """
        Automatically decide whether to skip remaining questions.

        Returns:
            True if should skip, False if should continue
        """
        if self.current_mode == AssessmentMode.COMPLETE:
            return False

        elif self.current_mode == AssessmentMode.SMART:
            return self._smart_should_ask(risk_answers)

        return False

    def get_mode_description(self) -> str:
        """Get current mode description."""
        config = self.MODES[self.current_mode]
        if self.language == 'zh':
            return f"{config.name_zh}: {config.description_zh}"
        else:
            return f"{config.name}: {config.description}"
