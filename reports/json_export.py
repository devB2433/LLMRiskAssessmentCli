"""JSON report generator."""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any


class JSONReport:
    """Generate JSON format reports."""

    def generate(self, results: Dict[str, Any], output_dir: Path) -> Path:
        """Generate JSON report."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"security_assessment_{timestamp}.json"
        output_path = output_dir / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

        return output_path
