from __future__ import annotations

import allure

from opencart.data import UserFactory
from opencart.modules.account import AuthService, RegistrationService
from opencart.services import ServiceContext


@allure.feature("Account Management")
@allure.story("User can self-register and log back in")
def test_user_can_register_and_login(service_ctx: ServiceContext) -> None:
    user = UserFactory.build()

    registration_service = RegistrationService(service_ctx)
    success_page = registration_service.register(user)
    assert "Your Account Has Been Created" in success_page.success_message()

    dashboard_page = success_page.proceed_to_account()
    dashboard_page.assert_logged_in()

    logout_page = dashboard_page.logout()
    logout_page.continue_to_home()

    auth_service = AuthService(service_ctx)
    dashboard_after_login = auth_service.login(email=user.email, password=user.password)
    dashboard_after_login.assert_logged_in()
