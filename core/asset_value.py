"""Asset value assessment for risk management."""

from typing import Dict, Any, List
from dataclasses import dataclass
from enum import Enum


class AssetCriticality(Enum):
    """Asset criticality levels."""
    CRITICAL = "critical"  # 关键业务，停机造成重大损失
    HIGH = "high"          # 重要业务，影响较大
    MEDIUM = "medium"      # 一般业务，影响中等
    LOW = "low"            # 非关键业务，影响较小


class DataSensitivity(Enum):
    """Data sensitivity levels."""
    HIGHLY_SENSITIVE = "highly_sensitive"  # 高度敏感（个人隐私、商业机密）
    SENSITIVE = "sensitive"                # 敏感（内部数据）
    INTERNAL = "internal"                  # 内部（一般业务数据）
    PUBLIC = "public"                      # 公开


@dataclass
class AssetValue:
    """Asset value assessment result."""
    criticality: AssetCriticality
    data_sensitivity: DataSensitivity
    business_impact_score: float  # 0-100
    financial_impact: str  # 财务影响描述
    user_count: int  # 用户数量
    connected_systems: List[str]  # 连接的系统
    value_score: float  # 综合价值评分 0-100


class AssetValueAssessor:
    """Assesses the value of AI assets for risk management."""

    # 资产价值评估问题
    ASSESSMENT_QUESTIONS = {
        'zh': [
            {
                'id': 'criticality',
                'question': '该AI系统对业务的重要性？',
                'options': [
                    ('critical', '关键业务 - 系统停机会造成重大业务损失'),
                    ('high', '重要业务 - 系统故障会显著影响业务'),
                    ('medium', '一般业务 - 系统故障影响有限'),
                    ('low', '非关键业务 - 系统故障影响很小')
                ]
            },
            {
                'id': 'data_sensitivity',
                'question': '系统处理的数据敏感程度？',
                'options': [
                    ('highly_sensitive', '高度敏感 - 个人隐私、商业机密、金融数据'),
                    ('sensitive', '敏感 - 内部业务数据、客户信息'),
                    ('internal', '内部 - 一般业务数据'),
                    ('public', '公开 - 公开可访问的数据')
                ]
            },
            {
                'id': 'user_count',
                'question': '系统的用户规模？',
                'type': 'choice',
                'options': [
                    ('large', '大规模 - 10万+用户'),
                    ('medium', '中等规模 - 1万-10万用户'),
                    ('small', '小规模 - 1000-1万用户'),
                    ('minimal', '最小规模 - <1000用户')
                ]
            },
            {
                'id': 'financial_impact',
                'question': '系统故障的财务影响？',
                'type': 'choice',
                'options': [
                    ('catastrophic', '灾难性 - >100万/天'),
                    ('major', '重大 - 10万-100万/天'),
                    ('moderate', '中等 - 1万-10万/天'),
                    ('minor', '轻微 - <1万/天')
                ]
            },
            {
                'id': 'connected_systems',
                'question': '连接了哪些关键系统？（多选）',
                'type': 'multiple',
                'options': [
                    ('payment', '支付系统'),
                    ('user_auth', '用户认证系统'),
                    ('database', '核心数据库'),
                    ('external_api', '外部关键API'),
                    ('iot', '物联网设备'),
                    ('none', '无关键系统连接')
                ]
            },
            {
                'id': 'regulatory',
                'question': '是否受到严格监管？',
                'type': 'choice',
                'options': [
                    ('yes_strict', '是 - 金融、医疗等严格监管行业'),
                    ('yes_moderate', '是 - 一般监管要求'),
                    ('no', '否')
                ]
            },
            {
                'id': 'reputation',
                'question': '系统故障对品牌声誉的影响？',
                'type': 'choice',
                'options': [
                    ('severe', '严重 - 可能导致品牌危机'),
                    ('significant', '显著 - 会影响客户信任'),
                    ('moderate', '中等 - 有一定负面影响'),
                    ('minimal', '轻微 - 影响很小')
                ]
            }
        ],
        'en': [
            {
                'id': 'criticality',
                'question': 'Business criticality of this AI system?',
                'options': [
                    ('critical', 'Critical - System downtime causes major business loss'),
                    ('high', 'High - System failure significantly impacts business'),
                    ('medium', 'Medium - System failure has limited impact'),
                    ('low', 'Low - System failure has minimal impact')
                ]
            },
            # ... English versions
        ]
    }

    def __init__(self, language: str = 'zh'):
        self.language = language
        self.questions = self.ASSESSMENT_QUESTIONS[language]

    def calculate_asset_value(self, answers: Dict[str, Any]) -> AssetValue:
        """Calculate asset value based on answers."""
        # 业务关键性评分
        criticality_scores = {
            'critical': 100,
            'high': 75,
            'medium': 50,
            'low': 25
        }

        # 数据敏感性评分
        sensitivity_scores = {
            'highly_sensitive': 100,
            'sensitive': 75,
            'internal': 50,
            'public': 25
        }

        # 用户规模评分
        user_scores = {
            'large': 100,
            'medium': 70,
            'small': 40,
            'minimal': 20
        }

        # 财务影响评分
        financial_scores = {
            'catastrophic': 100,
            'major': 75,
            'moderate': 50,
            'minor': 25
        }

        # 监管评分
        regulatory_scores = {
            'yes_strict': 100,
            'yes_moderate': 60,
            'no': 20
        }

        # 声誉影响评分
        reputation_scores = {
            'severe': 100,
            'significant': 75,
            'moderate': 50,
            'minimal': 25
        }

        # 计算各维度得分
        criticality_score = criticality_scores.get(answers.get('criticality', 'medium'), 50)
        sensitivity_score = sensitivity_scores.get(answers.get('data_sensitivity', 'internal'), 50)
        user_score = user_scores.get(answers.get('user_count', 'small'), 40)
        financial_score = financial_scores.get(answers.get('financial_impact', 'moderate'), 50)
        regulatory_score = regulatory_scores.get(answers.get('regulatory', 'no'), 20)
        reputation_score = reputation_scores.get(answers.get('reputation', 'moderate'), 50)

        # 连接系统加分
        connected_systems = answers.get('connected_systems', [])
        connection_bonus = len([s for s in connected_systems if s != 'none']) * 5

        # 综合价值评分（加权平均）
        value_score = (
            criticality_score * 0.25 +
            sensitivity_score * 0.20 +
            financial_score * 0.20 +
            user_score * 0.15 +
            regulatory_score * 0.10 +
            reputation_score * 0.10 +
            connection_bonus
        )

        value_score = min(100, value_score)  # 上限100

        # 业务影响评分
        business_impact_score = (criticality_score + financial_score + reputation_score) / 3

        return AssetValue(
            criticality=AssetCriticality(answers.get('criticality', 'medium')),
            data_sensitivity=DataSensitivity(answers.get('data_sensitivity', 'internal')),
            business_impact_score=business_impact_score,
            financial_impact=answers.get('financial_impact', 'moderate'),
            user_count=self._parse_user_count(answers.get('user_count', 'small')),
            connected_systems=connected_systems,
            value_score=value_score
        )

    def _parse_user_count(self, user_range: str) -> int:
        """Parse user count range to approximate number."""
        mapping = {
            'large': 100000,
            'medium': 50000,
            'small': 5000,
            'minimal': 500
        }
        return mapping.get(user_range, 5000)

    def get_risk_multiplier(self, asset_value: AssetValue) -> float:
        """Get risk multiplier based on asset value."""
        # 根据资产价值调整风险评分的乘数
        if asset_value.value_score >= 80:
            return 2.0  # 高价值资产，风险加倍
        elif asset_value.value_score >= 60:
            return 1.5
        elif asset_value.value_score >= 40:
            return 1.2
        else:
            return 1.0

    def generate_value_report(self, asset_value: AssetValue, language: str = 'zh') -> str:
        """Generate asset value assessment report."""
        if language == 'zh':
            return f"""
## 资产价值评估

**综合价值评分**: {asset_value.value_score:.1f}/100

### 关键指标
- **业务关键性**: {asset_value.criticality.value}
- **数据敏感性**: {asset_value.data_sensitivity.value}
- **业务影响评分**: {asset_value.business_impact_score:.1f}/100
- **预估用户数**: {asset_value.user_count:,}
- **连接系统数**: {len(asset_value.connected_systems)}

### 风险调整系数
基于资产价值，风险评分将乘以 **{self.get_risk_multiplier(asset_value):.1f}x**

### 价值等级
{self._get_value_tier_zh(asset_value.value_score)}

### 建议
{self._get_recommendations_zh(asset_value)}
"""
        else:
            return f"""
## Asset Value Assessment

**Overall Value Score**: {asset_value.value_score:.1f}/100

### Key Metrics
- **Business Criticality**: {asset_value.criticality.value}
- **Data Sensitivity**: {asset_value.data_sensitivity.value}
- **Business Impact Score**: {asset_value.business_impact_score:.1f}/100
- **Estimated Users**: {asset_value.user_count:,}
- **Connected Systems**: {len(asset_value.connected_systems)}

### Risk Adjustment Factor
Based on asset value, risk scores will be multiplied by **{self.get_risk_multiplier(asset_value):.1f}x**
"""

    def _get_value_tier_zh(self, score: float) -> str:
        """Get value tier description in Chinese."""
        if score >= 80:
            return "🔴 **极高价值资产** - 需要最高级别的安全保护"
        elif score >= 60:
            return "🟠 **高价值资产** - 需要加强安全措施"
        elif score >= 40:
            return "🟡 **中等价值资产** - 需要标准安全保护"
        else:
            return "🟢 **一般价值资产** - 基础安全保护即可"

    def _get_recommendations_zh(self, asset_value: AssetValue) -> str:
        """Get recommendations based on asset value."""
        recommendations = []

        if asset_value.value_score >= 80:
            recommendations.append("- 实施最高级别的安全控制")
            recommendations.append("- 24/7监控和快速响应")
            recommendations.append("- 定期安全审计和渗透测试")

        if asset_value.criticality == AssetCriticality.CRITICAL:
            recommendations.append("- 建立灾难恢复计划")
            recommendations.append("- 实施高可用架构")

        if asset_value.data_sensitivity == DataSensitivity.HIGHLY_SENSITIVE:
            recommendations.append("- 加强数据加密和访问控制")
            recommendations.append("- 实施数据泄露防护(DLP)")

        if len(asset_value.connected_systems) > 3:
            recommendations.append("- 加强系统间的安全隔离")
            recommendations.append("- 实施零信任架构")

        return '\n'.join(recommendations) if recommendations else "- 保持标准安全实践"
