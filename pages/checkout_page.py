import logging
from selenium.webdriver.common.by import By

log = logging.getLogger(__name__)


class CheckoutPage:
    NOMBRE = (By.ID, "first-name")
    APELLIDO = (By.ID, "last-name")
    CODIGO_POSTAL = (By.ID, "postal-code")
    CONTINUAR = (By.ID, "continue")
    FINALIZAR = (By.ID, "finish")
    MENSAJE_FINAL = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver

    def completar_datos(self, nombre, apellido, cp):
        log.info("Completando datos del comprador: %s %s", nombre, apellido)
        self.driver.find_element(*self.NOMBRE).send_keys(nombre)
        self.driver.find_element(*self.APELLIDO).send_keys(apellido)
        self.driver.find_element(*self.CODIGO_POSTAL).send_keys(cp)

    def continuar(self):
        log.info("Continuando con el checkout")
        self.driver.find_element(*self.CONTINUAR).click()

    def finalizar(self):
        log.info("Finalizando la compra")
        self.driver.find_element(*self.FINALIZAR).click()

    def mensaje_final(self):
        return self.driver.find_element(*self.MENSAJE_FINAL).text