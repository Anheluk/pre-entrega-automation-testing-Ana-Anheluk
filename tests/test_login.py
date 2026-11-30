import pytest
from utils.data_reader import leer_csv
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.mark.parametrize("user,pwd,esperado", leer_csv("login_data.csv"))
def test_login(driver, user, pwd, esperado):
    driver.get("https://www.saucedemo.com")
    driver.find_element("id", "user-name").send_keys(user)
    driver.find_element("id", "password").send_keys(pwd)
    driver.find_element("id", "login-button").click()

    if esperado == "ok":
        assert "inventory" in driver.current_url
    else:
        error = driver.find_element("css selector", "[data-test='error']")
        assert error.is_displayed()