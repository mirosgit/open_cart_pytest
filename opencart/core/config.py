from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:

    base_url: str = os.getenv("OPENCART_BASE_URL", "https://tutorialsninja.com/demo")
    implicit_wait: float = float(os.getenv("OPENCART_IMPLICIT_WAIT", "2.5"))
    explicit_wait: float = float(os.getenv("OPENCART_EXPLICIT_WAIT", "10"))
    artifacts_dir: Path = Path(os.getenv("OPENCART_ARTIFACTS", "artifacts"))


config = Config()

config.artifacts_dir.mkdir(parents=True, exist_ok=True)
for subfolder in ("screens", "video", "trace"):
    (config.artifacts_dir / subfolder).mkdir(parents=True, exist_ok=True)
