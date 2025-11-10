from __future__ import annotations

from typing import TYPE_CHECKING, Tuple

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait

from opencart.core.config import config

if TYPE_CHECKING:
    from opencart.utils.tracing import ActionTracer

Locator = Tuple[str, str]


class BasePage:

    def __init__(self, driver: WebDriver, trace: ActionTracer | None = None):
        self.driver = driver
        self._trace = trace
        self._wait = WebDriverWait(driver, config.explicit_wait)

    def log_step(self, message: str) -> None:
        if self._trace:
            self._trace.add_step(message)

    def open(self, path: str = "") -> None:
        self.log_step(f"Open URL: {config.base_url}{path}")
        self.driver.get(f"{config.base_url}{path}")

    def _wait_visible(self, locator: Locator) -> WebElement:
        return self._wait.until(ec.visibility_of_element_located(locator))

    def click(self, locator: Locator) -> None:
        self.log_step(f"Click {locator}")
        self._wait.until(ec.element_to_be_clickable(locator)).click()

    def type(self, locator: Locator, value: str, clear: bool = True) -> None:
        self.log_step(f"Type into {locator}: {value}")
        element = self._wait_visible(locator)
        if clear:
            element.clear()
        element.send_keys(value)

    def get_text(self, locator: Locator) -> str:
        text = self._wait_visible(locator).text.strip()
        self.log_step(f"Read text from {locator}: {text}")
        return text
