from __future__ import annotations

from dataclasses import dataclass

from selenium.webdriver.remote.webdriver import WebDriver

from opencart.utils import ActionTracer, VideoRecorder


@dataclass
class ServiceContext:

    driver: WebDriver
    trace: ActionTracer
    video: VideoRecorder
