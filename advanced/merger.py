from pathlib import Path

from config import NAME_PLACEHOLDER


class MailMerger:
    def __init__(self, template_path: Path, names_path: Path) -> None:
        self._template_path = template_path
        self._names_path = names_path

    def load_template(self) -> str:
        return self._template_path.read_text()

    def load_names(self) -> list[str]:
        return [
            name.strip()
            for name in self._names_path.read_text().splitlines()
            if name.strip()
        ]

    def generate(self, template: str, name: str) -> str:
        return template.replace(NAME_PLACEHOLDER, name)
