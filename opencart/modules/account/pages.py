from __future__ import annotations

from opencart.data import UserData
from opencart.locators import HeaderLocators
from opencart.modules.account.locators import (
    AccountDashboardLocators,
    AccountLoginLocators,
    AccountLogoutLocators,
    AccountRegisterFormLocators,
    AccountSidebarLocators,
    AccountSuccessLocators,
)
from opencart.pages import BasePage


class AccountNavigation(BasePage):

    def open_dropdown(self) -> None:
        self.log_step("Open My Account dropdown")
        self.click(HeaderLocators.MY_ACCOUNT_TOGGLE)

    def go_to_registration(self) -> "AccountRegisterPage":
        self.open_dropdown()
        self.click(HeaderLocators.REGISTER_LINK)
        return AccountRegisterPage(self.driver, self._trace)

    def go_to_login(self) -> "AccountLoginPage":
        self.open_dropdown()
        self.click(HeaderLocators.LOGIN_LINK)
        return AccountLoginPage(self.driver, self._trace)

    def logout(self) -> "AccountLogoutPage":
        self.log_step("Click Logout from sidebar")
        self.click(AccountSidebarLocators.LOGOUT_LINK)
        return AccountLogoutPage(self.driver, self._trace)


class HomePage(BasePage):
    def __init__(self, driver, trace=None):
        super().__init__(driver, trace)
        self._account_nav = AccountNavigation(driver, trace)

    def load(self) -> "HomePage":
        self.open("/")
        return self

    def go_to_registration(self) -> "AccountRegisterPage":
        self.log_step("Navigate to registration form")
        return self._account_nav.go_to_registration()

    def go_to_login(self) -> "AccountLoginPage":
        self.log_step("Navigate to login form")
        return self._account_nav.go_to_login()


class AccountRegisterPage(BasePage):
    LOCATORS = AccountRegisterFormLocators

    def fill_form(self, user: UserData) -> None:
        self.log_step(f"Fill registration form for {user.email}")
        self.type(self.LOCATORS.FIRST_NAME, user.first_name)
        self.type(self.LOCATORS.LAST_NAME, user.last_name)
        self.type(self.LOCATORS.EMAIL, user.email)
        self.type(self.LOCATORS.TELEPHONE, user.telephone)
        self.type(self.LOCATORS.PASSWORD, user.password)
        self.type(self.LOCATORS.CONFIRM, user.confirm_password)
        self._set_newsletter(user.subscribe_newsletter)
        self.click(self.LOCATORS.PRIVACY_POLICY)

    def _set_newsletter(self, subscribe: bool) -> None:
        locator = (
            self.LOCATORS.NEWSLETTER_YES
            if subscribe
            else self.LOCATORS.NEWSLETTER_NO
        )
        self.click(locator)

    def submit(self) -> "AccountSuccessPage":
        self.log_step("Submit registration form")
        self.click(self.LOCATORS.CONTINUE_BUTTON)
        return AccountSuccessPage(self.driver, self._trace)


class AccountSuccessPage(BasePage):
    LOCATORS = AccountSuccessLocators

    def success_message(self) -> str:
        return self.get_text(self.LOCATORS.SUCCESS_HEADER)

    def proceed_to_account(self) -> "AccountDashboardPage":
        self.log_step("Proceed from success page to dashboard")
        self.click(self.LOCATORS.CONTINUE_BUTTON)
        return AccountDashboardPage(self.driver, self._trace)


class AccountDashboardPage(BasePage):
    LOCATORS = AccountDashboardLocators

    def __init__(self, driver, trace=None):
        super().__init__(driver, trace)
        self._account_nav = AccountNavigation(driver, trace)

    def assert_logged_in(self) -> None:
        breadcrumb = self.get_text(self.LOCATORS.BREADCRUMB)
        assert "Account" in breadcrumb, "User was not redirected to Account dashboard."

    def logout(self) -> "AccountLogoutPage":
        self.log_step("Log out from account")
        return self._account_nav.logout()


class AccountLogoutPage(BasePage):
    LOCATORS = AccountLogoutLocators

    def continue_to_home(self) -> "HomePage":
        self.log_step("Return to home page after logout")
        self.click(self.LOCATORS.CONTINUE_BUTTON)
        return HomePage(self.driver, self._trace)


class AccountLoginPage(BasePage):
    LOCATORS = AccountLoginLocators

    def login(self, *, email: str, password: str) -> AccountDashboardPage:
        self.log_step(f"Login as {email}")
        self.type(self.LOCATORS.EMAIL, email)
        self.type(self.LOCATORS.PASSWORD, password)
        self.click(self.LOCATORS.LOGIN_BUTTON)
        return AccountDashboardPage(self.driver, self._trace)
