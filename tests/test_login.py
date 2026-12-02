import pytest
from pages.login_page import LoginPage
from utils.data_reader import leer_csv


@pytest.mark.parametrize("user,pwd,esperado", leer_csv("login_data.csv"))
def test_login(driver, user, pwd, esperado):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(user, pwd)

    if esperado == "ok":
        assert "inventory" in driver.current_url
    else:
        assert login_page.mensaje_error().is_displayed()