from __future__ import annotations

from pathlib import Path

import allure
from allure_commons.types import AttachmentType

from opencart.utils.tracing import ActionTracer


def attach_screenshot(driver, name: str = "screenshot") -> None:
    png = driver.get_screenshot_as_png()
    allure.attach(png, name=name, attachment_type=AttachmentType.PNG)


def attach_trace(trace: ActionTracer, name: str = "ui-trace") -> None:
    if len(trace) == 0:
        return
    allure.attach(trace.to_json(), name=name, attachment_type=AttachmentType.JSON)


def attach_video(path: Path | None, name: str = "execution-video") -> None:
    if not path or not path.exists():
        return
    allure.attach(
        path.read_bytes(),
        name=name,
        attachment_type=AttachmentType.MP4,
    )
