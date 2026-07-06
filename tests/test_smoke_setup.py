import pytest

from config.settings import BASE_URL


@pytest.mark.ui
@pytest.mark.smoke
def test_open_saucedemo(driver):
    driver.get(BASE_URL)

    assert "Swag Labs" in driver.title