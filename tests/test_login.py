import pytest

from pages.login_page import LoginPage
from utils.data_reader import read_users_csv


@pytest.mark.ui
@pytest.mark.parametrize(
    "username,password,should_login,description",
    read_users_csv()
)
def test_login(driver, username, password, should_login, description):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.login(username, password)

    if should_login:
        assert "inventory.html" in driver.current_url
    else:
        assert login_page.is_login_error_displayed()