from datetime import datetime
from pathlib import Path

import pytest
from pytest_html import extras
from selenium import webdriver


SCREENSHOTS_DIR = Path("reports/screens")
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    browser = webdriver.Chrome(options=options)

    yield browser

    browser.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")

        if browser:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = SCREENSHOTS_DIR / screenshot_name

            browser.save_screenshot(str(screenshot_path))

            report.extras = getattr(report, "extras", [])
            report.extras.append(extras.image(str(screenshot_path)))