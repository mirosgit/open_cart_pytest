# OpenCart Selenium Tests

UI test suite that covers the TutorialNinja OpenCart demo registration/login with Pytest, Selenium,
Page Object and service layers, Faker/Pydantic data factories, and Allure attachments
(screenshot, trace, and lightweight MP4 video built from screenshots).

## Getting started

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Set `CHROMEDRIVER` if you already have a driver binary. Otherwise
`webdriver-manager`/Selenium Manager will attempt to download one.

By default tests point to `https://tutorialsninja.com/demo`. Override with
`OPENCART_BASE_URL` if you host your own OpenCart instance.

## Running the test

```bash
pytest -s -v --alluredir=allure-results tests/test_user_registration.py
```

Generate the report afterwards:

```bash
allure serve allure-results
```

## Test scenarios

1. **User registration + login** (`tests/test_user_registration.py`)
   - Open home page → navigate to account registration via header dropdown.
   - Fill the account form with Faker-generated data, submit, and assert success banner.
   - Continue to the dashboard, verify the breadcrumb, then log out via sidebar.
   - Reopen the login form, authenticate with the newly created credentials, and confirm dashboard access again.

## Architecture notes

- `opencart/modules/<domain>` groups locators, pages, and services per feature (e.g. `modules/account/{locators,pages,services}.py`) to keep selectors/actions together.
- `opencart/locators/shared.py` keeps cross-module selectors (global header, footer, etc.), while module `locators.py` files store page-specific ones.
- Shared building blocks such as `BasePage` live outside the modules so other domains can reuse them.
- `opencart/services/service_context.py` wires driver/trace/video utilities and is injected into services/tests.
