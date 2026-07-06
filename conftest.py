from datetime import datetime
from pathlib import Path

import pytest
from pytest_html import extras
from selenium import webdriver

from config.settings import (
    BASE_URL,
    PASSWORD,
    STANDARD_USER,
)

from pages.login_page import LoginPage


SCREENSHOTS_DIR = Path("reports/screens")
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    options.add_argument("--guest")
    options.add_argument("--start-maximized")

    # Necesario para GitHub Actions
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)

    yield browser

    browser.quit()


@pytest.fixture
def driver_logged(driver):
    login = LoginPage(driver)

    login.open()
    login.login(STANDARD_USER, PASSWORD)

    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")

        if browser:
            screenshot = (
                SCREENSHOTS_DIR /
                f"{item.name}_{datetime.now():%Y%m%d_%H%M%S}.png"
            )

            browser.save_screenshot(str(screenshot))

            report.extras = getattr(report, "extras", [])
            report.extras.append(
                extras.image(str(screenshot))
            )