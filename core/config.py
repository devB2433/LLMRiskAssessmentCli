"""Configuration management system."""

import yaml
import json
from pathlib import Path
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field


@dataclass
class AssessmentConfig:
    """Assessment configuration."""
    language: str = 'zh'
    enable_llm_analysis: bool = True
    auto_save: bool = True
    save_interval: int = 5


@dataclass
class ScoringConfig:
    """Scoring configuration."""
    algorithm: str = 'weighted'
    pass_threshold: int = 60
    severity_weights: Dict[str, float] = field(default_factory=lambda: {
        'Critical': 2.0,
        'High': 1.5,
        'Medium': 1.0,
        'Low': 0.5
    })


@dataclass
class ReportingConfig:
    """Reporting configuration."""
    default_format: str = 'markdown'
    include_llm_analysis: bool = True
    include_recommendations: bool = True
    output_directory: str = 'reports_output'


class ConfigManager:
    """Manages application configuration."""

    def __init__(self, config_file: Optional[Path] = None):
        self.config_file = config_file
        self.assessment = AssessmentConfig()
        self.scoring = ScoringConfig()
        self.reporting = ReportingConfig()
        self.custom_settings: Dict[str, Any] = {}

        if config_file and config_file.exists():
            self.load_file(config_file)

    def load_file(self, config_file: Path):
        """Load configuration from file."""
        if config_file.suffix in ['.yaml', '.yml']:
            with open(config_file, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
        elif config_file.suffix == '.json':
            with open(config_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            raise ValueError(f"Unsupported config format: {config_file.suffix}")

        self._apply_config(data)

    def _apply_config(self, data: Dict[str, Any]):
        """Apply configuration data."""
        # Global/Assessment config
        if 'global' in data:
            global_cfg = data['global']
            self.assessment.language = global_cfg.get('language', self.assessment.language)
            self.assessment.enable_llm_analysis = global_cfg.get('enable_llm_analysis', self.assessment.enable_llm_analysis)
            self.assessment.auto_save = global_cfg.get('auto_save', self.assessment.auto_save)
            self.assessment.save_interval = global_cfg.get('save_interval', self.assessment.save_interval)

        # Scoring config
        if 'scoring' in data:
            scoring_cfg = data['scoring']
            self.scoring.algorithm = scoring_cfg.get('algorithm', self.scoring.algorithm)
            self.scoring.pass_threshold = scoring_cfg.get('pass_threshold', self.scoring.pass_threshold)
            if 'severity_weights' in scoring_cfg:
                self.scoring.severity_weights.update(scoring_cfg['severity_weights'])

        # Reporting config
        if 'reporting' in data:
            reporting_cfg = data['reporting']
            self.reporting.default_format = reporting_cfg.get('default_format', self.reporting.default_format)
            self.reporting.include_llm_analysis = reporting_cfg.get('include_llm_analysis', self.reporting.include_llm_analysis)
            self.reporting.include_recommendations = reporting_cfg.get('include_recommendations', self.reporting.include_recommendations)
            self.reporting.output_directory = reporting_cfg.get('output_directory', self.reporting.output_directory)

        # Custom settings
        for key, value in data.items():
            if key not in ['global', 'scoring', 'reporting']:
                self.custom_settings[key] = value

    def save_file(self, config_file: Path):
        """Save configuration to file."""
        data = self.to_dict()

        if config_file.suffix in ['.yaml', '.yml']:
            with open(config_file, 'w', encoding='utf-8') as f:
                yaml.dump(data, f, allow_unicode=True, default_flow_style=False)
        elif config_file.suffix == '.json':
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        else:
            raise ValueError(f"Unsupported config format: {config_file.suffix}")

    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            'global': {
                'language': self.assessment.language,
                'enable_llm_analysis': self.assessment.enable_llm_analysis,
                'auto_save': self.assessment.auto_save,
                'save_interval': self.assessment.save_interval
            },
            'scoring': {
                'algorithm': self.scoring.algorithm,
                'pass_threshold': self.scoring.pass_threshold,
                'severity_weights': self.scoring.severity_weights
            },
            'reporting': {
                'default_format': self.reporting.default_format,
                'include_llm_analysis': self.reporting.include_llm_analysis,
                'include_recommendations': self.reporting.include_recommendations,
                'output_directory': self.reporting.output_directory
            },
            **self.custom_settings
        }

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value."""
        return self.custom_settings.get(key, default)

    def set(self, key: str, value: Any):
        """Set configuration value."""
        self.custom_settings[key] = value

    @classmethod
    def create_default_config(cls, output_file: Path):
        """Create default configuration file."""
        config = cls()
        config.save_file(output_file)
