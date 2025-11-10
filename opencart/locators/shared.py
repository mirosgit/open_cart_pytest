from __future__ import annotations

from selenium.webdriver.common.by import By


class HeaderLocators:

    MY_ACCOUNT_TOGGLE = (
        By.CSS_SELECTOR,
        "a[title='My Account'], button[aria-label='My Account']",
    )
    REGISTER_LINK = (By.XPATH, "//a[text()='Register']")
    LOGIN_LINK = (By.XPATH, "//a[text()='Login']")
