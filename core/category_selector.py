"""Risk category selection for flexible assessment."""

from typing import List, Dict, Any
from dataclasses import dataclass


@dataclass
class RiskCategory:
    """Risk category definition."""
    id: str
    name: str
    name_zh: str
    description: str
    description_zh: str
    risk_count: int
    enabled: bool = True


class RiskCategoryManager:
    """Manages risk category selection."""

    # 预定义的风险类别
    CATEGORIES = {
        'owasp_llm': RiskCategory(
            id='owasp_llm',
            name='OWASP LLM Top 10',
            name_zh='OWASP LLM Top 10',
            description='OWASP Top 10 risks for Large Language Models',
            description_zh='OWASP大语言模型十大风险',
            risk_count=10
        ),
        'ai_agent': RiskCategory(
            id='ai_agent',
            name='AI Agent Top 10',
            name_zh='AI Agent Top 10',
            description='Top 10 security risks specific to AI Agents',
            description_zh='AI Agent特定的十大安全风险',
            risk_count=10
        ),
        'model_security': RiskCategory(
            id='model_security',
            name='Model Security',
            name_zh='模型安全',
            description='AI model-specific security risks',
            description_zh='AI模型特定安全风险',
            risk_count=3
        ),
        'operations': RiskCategory(
            id='operations',
            name='Operations & Deployment',
            name_zh='运维与部署',
            description='Operational and deployment security risks',
            description_zh='运维和部署安全风险',
            risk_count=3
        ),
        'privacy': RiskCategory(
            id='privacy',
            name='Privacy & Compliance',
            name_zh='隐私与合规',
            description='Data privacy and regulatory compliance',
            description_zh='数据隐私和监管合规',
            risk_count=3
        ),
        'business': RiskCategory(
            id='business',
            name='Business Continuity',
            name_zh='业务连续性',
            description='Business continuity and availability risks',
            description_zh='业务连续性和可用性风险',
            risk_count=2
        ),
        'ethics': RiskCategory(
            id='ethics',
            name='Ethics & Bias',
            name_zh='伦理与偏见',
            description='Ethical concerns and algorithmic bias',
            description_zh='伦理问题和算法偏见',
            risk_count=3
        ),
        'supply_chain': RiskCategory(
            id='supply_chain',
            name='Supply Chain',
            name_zh='供应链',
            description='Third-party and supply chain risks',
            description_zh='第三方和供应链风险',
            risk_count=2
        ),
        'custom': RiskCategory(
            id='custom',
            name='Custom Risks',
            name_zh='自定义风险',
            description='User-defined custom risks',
            description_zh='用户自定义风险',
            risk_count=0  # 动态计算
        )
    }

    def __init__(self, language: str = 'zh'):
        self.language = language
        self.selected_categories: List[str] = []

    def get_all_categories(self) -> List[RiskCategory]:
        """Get all available risk categories."""
        return list(self.CATEGORIES.values())

    def get_category_display(self, category: RiskCategory) -> str:
        """Get display string for a category."""
        if self.language == 'zh':
            return f"{category.name_zh} ({category.risk_count}个风险)"
        else:
            return f"{category.name} ({category.risk_count} risks)"

    def select_categories(self, category_ids: List[str]):
        """Select categories for assessment."""
        self.selected_categories = [
            cid for cid in category_ids
            if cid in self.CATEGORIES
        ]

    def get_selected_categories(self) -> List[RiskCategory]:
        """Get selected categories."""
        return [
            self.CATEGORIES[cid]
            for cid in self.selected_categories
            if cid in self.CATEGORIES
        ]

    def filter_risks_by_categories(self, all_risks: List[Any]) -> List[Any]:
        """Filter risks based on selected categories."""
        if not self.selected_categories:
            return all_risks

        filtered = []
        for risk in all_risks:
            # 检查风险的类别
            risk_category = getattr(risk, 'category', None)

            # OWASP LLM risks
            if 'owasp_llm' in self.selected_categories and risk.id.startswith('LLM'):
                filtered.append(risk)
            # AI Agent risks
            elif 'ai_agent' in self.selected_categories and risk.id.startswith('AGENT'):
                filtered.append(risk)
            # Extended risks by category
            elif risk_category in self.selected_categories:
                filtered.append(risk)
            # Custom risks
            elif 'custom' in self.selected_categories and risk.id.startswith('CUSTOM'):
                filtered.append(risk)

        return filtered

    def get_selection_prompt(self) -> Dict[str, Any]:
        """Get prompt for category selection."""
        if self.language == 'zh':
            return {
                'title': '选择评估类别',
                'description': '请选择要评估的风险类别（可多选）',
                'categories': [
                    {
                        'id': cat.id,
                        'label': f"{cat.name_zh} ({cat.risk_count}个)",
                        'description': cat.description_zh
                    }
                    for cat in self.get_all_categories()
                    if cat.risk_count > 0 or cat.id == 'custom'
                ]
            }
        else:
            return {
                'title': 'Select Assessment Categories',
                'description': 'Choose risk categories to assess (multiple selection)',
                'categories': [
                    {
                        'id': cat.id,
                        'label': f"{cat.name} ({cat.risk_count})",
                        'description': cat.description
                    }
                    for cat in self.get_all_categories()
                    if cat.risk_count > 0 or cat.id == 'custom'
                ]
            }

    def get_preset_selections(self) -> Dict[str, List[str]]:
        """Get preset category selections."""
        return {
            'quick': ['owasp_llm', 'ai_agent'],  # 快速评估
            'comprehensive': list(self.CATEGORIES.keys()),  # 全面评估
            'core': ['owasp_llm', 'ai_agent', 'model_security'],  # 核心风险
            'compliance': ['privacy', 'ethics', 'business'],  # 合规重点
            'technical': ['model_security', 'operations', 'supply_chain']  # 技术重点
        }

    def apply_preset(self, preset_name: str):
        """Apply a preset selection."""
        presets = self.get_preset_selections()
        if preset_name in presets:
            self.selected_categories = presets[preset_name]
