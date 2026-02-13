from __future__ import annotations

from pathlib import Path
from typing import Optional

try:
    import allure
except Exception:  # pragma: no cover - optional dependency
    allure = None


def attach_screenshot(path: str | Path, name: Optional[str] = None) -> None:
    if not allure:
        return
    file_path = Path(path)
    if not file_path.exists():
        return
    allure.attach.file(
        str(file_path),
        name=name or file_path.stem,
        attachment_type=allure.attachment_type.PNG,
    )
