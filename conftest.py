from __future__ import annotations

import os
from pathlib import Path
from typing import Generator

import allure
import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from opencart.core.config import config
from opencart.services import ServiceContext
from opencart.utils import allure as allure_utils
from opencart.utils.tracing import ActionTracer
from opencart.utils.video import VideoRecorder


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run UI tests in headed mode.",
    )


@pytest.fixture
def trace_logger() -> ActionTracer:
    return ActionTracer()


@pytest.fixture
def video_recorder() -> VideoRecorder:
    return VideoRecorder(config.artifacts_dir / "video")


def _build_chrome_options(*, headed: bool) -> Options:
    options = Options()
    if not headed and os.getenv("OPENCART_HEADLESS", "1") != "0":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return options


def _build_chrome_service() -> Service:
    driver_path = os.getenv("CHROMEDRIVER")
    if driver_path and Path(driver_path).exists():
        return Service(driver_path)
    try:
        return Service(ChromeDriverManager().install())
    except Exception as exc:
        raise RuntimeError(
            "Chromedriver could not be provisioned automatically. "
            "Set CHROMEDRIVER to an existing driver binary."
        ) from exc


@pytest.fixture
def driver(request: pytest.FixtureRequest) -> Generator[webdriver.Chrome, None, None]:
    headed = request.config.getoption("--headed")
    options = _build_chrome_options(headed=headed)
    service = _build_chrome_service()
    try:
        browser = webdriver.Chrome(service=service, options=options)
    except WebDriverException as exc:
        raise RuntimeError("Failed to initialize Chrome WebDriver") from exc
    browser.set_page_load_timeout(30)
    browser.implicitly_wait(config.implicit_wait)
    request.node._driver = browser
    yield browser
    browser.quit()


@pytest.fixture
def service_ctx(
    driver: webdriver.Chrome,
    trace_logger: ActionTracer,
    video_recorder: VideoRecorder,
) -> ServiceContext:
    return ServiceContext(driver=driver, trace=trace_logger, video=video_recorder)


@pytest.fixture(autouse=True)
def artifact_manager(
    request: pytest.FixtureRequest,
    driver: webdriver.Chrome,
    trace_logger: ActionTracer,
    video_recorder: VideoRecorder,
) -> Generator[None, None, None]:
    yield
    test_name = request.node.name.replace("/", "_")
    allure_utils.attach_screenshot(driver, f"{test_name}-final")
    allure_utils.attach_trace(trace_logger, f"{test_name}-trace")
    rep_call = getattr(request.node, "rep_call", None)
    failed = bool(rep_call and rep_call.failed)
    if failed:
        video_path = video_recorder.export(test_name)
        allure_utils.attach_video(video_path, f"{test_name}-video")


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
    driver = getattr(item, "_driver", None)
    if rep.when == "call" and rep.failed and driver:
        allure.attach(
            driver.get_screenshot_as_png(),
            name=f"{item.name}-failure",
            attachment_type=allure.attachment_type.PNG,
        )
