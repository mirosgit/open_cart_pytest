from __future__ import annotations

from opencart.data import UserData
from opencart.modules.account import HomePage
from opencart.services import ServiceContext


class RegistrationService:

    def __init__(self, ctx: ServiceContext):
        self._ctx = ctx

    def register(self, user: UserData):
        driver = self._ctx.driver
        home = HomePage(driver, self._ctx.trace).load()
        self._ctx.video.capture_frame(driver, "Home page loaded")

        register_page = home.go_to_registration()
        self._ctx.video.capture_frame(driver, "Registration form opened")
        register_page.fill_form(user)
        self._ctx.video.capture_frame(driver, "Registration form filled")
        success_page = register_page.submit()
        self._ctx.video.capture_frame(driver, "Registration submitted")
        return success_page


class AuthService:

    def __init__(self, ctx: ServiceContext):
        self._ctx = ctx

    def login(self, *, email: str, password: str):
        driver = self._ctx.driver
        home = HomePage(driver, self._ctx.trace).load()
        login_page = home.go_to_login()
        self._ctx.video.capture_frame(driver, "Login page opened")
        dashboard = login_page.login(email=email, password=password)
        self._ctx.video.capture_frame(driver, "Login form submitted")
        return dashboard
