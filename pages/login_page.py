import logging
from selenium.webdriver.common.by import By

log = logging.getLogger(__name__)


class LoginPage:
    URL = "https://www.saucedemo.com"
    USUARIO = (By.ID, "user-name")
    CLAVE = (By.ID, "password")
    BOTON = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver

    def abrir(self):
        log.info("Abriendo %s", self.URL)
        self.driver.get(self.URL)

    def login(self, usuario, clave):
        log.info("Login con usuario: %s", usuario)
        self.driver.find_element(*self.USUARIO).send_keys(usuario)
        self.driver.find_element(*self.CLAVE).send_keys(clave)
        self.driver.find_element(*self.BOTON).click()

    def mensaje_error(self):
        return self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']")