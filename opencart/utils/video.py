from __future__ import annotations

from io import BytesIO
from pathlib import Path
from typing import List, Tuple

import imageio.v2 as imageio
from selenium.webdriver.remote.webdriver import WebDriver


class VideoRecorder:

    def __init__(self, output_dir: Path, max_frames: int = 25, fps: int = 1):
        self._output_dir = output_dir
        self._max_frames = max_frames
        self._fps = fps
        self._frames: List[Tuple[str, bytes]] = []

    def capture_frame(self, driver: WebDriver, label: str) -> None:
        if len(self._frames) >= self._max_frames:
            return
        png_bytes = driver.get_screenshot_as_png()
        self._frames.append((label, png_bytes))

    def export(self, name: str) -> Path | None:
        if not self._frames:
            return None
        output_path = self._output_dir / f"{name}.mp4"
        with imageio.get_writer(output_path, fps=self._fps, codec="libx264") as writer:
            for label, frame in self._frames:
                image = imageio.imread(BytesIO(frame))
                writer.append_data(image)
        return output_path
