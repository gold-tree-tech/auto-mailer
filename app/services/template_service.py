"""Template loading and simple placeholder rendering service."""

from pathlib import Path
from typing import Dict


class TemplateService:
    def __init__(self, base_dir: Path | None = None) -> None:
        # Default to app/content/email_templates
        self.base_dir = base_dir or (Path(__file__).resolve().parents[1] / "content" / "email_templates")

    def load(self, filename: str) -> str:
        path = (self.base_dir / filename).resolve()
        return path.read_text(encoding="utf-8")

    def render(self, filename: str, variables: Dict[str, str]) -> str:
        text = self.load(filename)
        for key, value in (variables or {}).items():
            text = text.replace(f"{{{{{key}}}}}", str(value))
        return text


