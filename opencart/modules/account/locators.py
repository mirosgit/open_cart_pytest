from __future__ import annotations

from selenium.webdriver.common.by import By


class AccountSidebarLocators:

    LOGOUT_LINK = (By.CSS_SELECTOR, "#column-right > div > a:nth-child(13)")


class AccountRegisterFormLocators:
    FIRST_NAME = (By.ID, "input-firstname")
    LAST_NAME = (By.ID, "input-lastname")
    EMAIL = (By.ID, "input-email")
    TELEPHONE = (By.ID, "input-telephone")
    PASSWORD = (By.ID, "input-password")
    CONFIRM = (By.ID, "input-confirm")
    NEWSLETTER_YES = (By.XPATH, "//input[@name='newsletter' and @value='1']")
    NEWSLETTER_NO = (By.XPATH, "//input[@name='newsletter' and @value='0']")
    PRIVACY_POLICY = (By.NAME, "agree")
    CONTINUE_BUTTON = (By.XPATH, "//input[@value='Continue']")


class AccountSuccessLocators:
    SUCCESS_HEADER = (By.CSS_SELECTOR, "#content h1")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, ".buttons a.btn-primary")


class AccountDashboardLocators:
    BREADCRUMB = (By.CSS_SELECTOR, "ul.breadcrumb li:last-child")


class AccountLogoutLocators:
    CONTINUE_BUTTON = (By.CSS_SELECTOR, ".buttons a")


class AccountLoginLocators:
    EMAIL = (By.ID, "input-email")
    PASSWORD = (By.ID, "input-password")
    LOGIN_BUTTON = (By.XPATH, "//input[@value='Login']")
