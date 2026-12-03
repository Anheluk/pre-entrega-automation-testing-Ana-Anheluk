import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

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
        self.espera = WebDriverWait(driver, 10)

    def _campos_completos(self, datos):
        return all(
            self.driver.find_element(*locator).get_attribute("value") == texto
            for locator, texto in datos
        )

    def _escribir_con_js(self, locator, texto):
        campo = self.driver.find_element(*locator)
        self.driver.execute_script(
            """
            const setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value').set;
            setter.call(arguments[0], arguments[1]);
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
            """,
            campo,
            texto,
        )

    def completar_datos(self, nombre, apellido, cp):
        log.info("Completando datos del comprador: %s %s", nombre, apellido)
        self.espera.until(EC.url_contains("checkout-step-one"))
        self.espera.until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        datos = [
            (self.NOMBRE, nombre),
            (self.APELLIDO, apellido),
            (self.CODIGO_POSTAL, cp),
        ]

        for intento in range(1, 4):
            for locator, texto in datos:
                campo = self.espera.until(EC.element_to_be_clickable(locator))
                campo.clear()
                campo.send_keys(texto)
            if self._campos_completos(datos):
                return
            log.warning("Los campos no quedaron completos, reintento %s", intento)

        log.warning("Escribiendo los campos con JavaScript como último recurso")
        for locator, texto in datos:
            self._escribir_con_js(locator, texto)
        assert self._campos_completos(datos), "No se pudieron completar los datos"

    def continuar(self):
        log.info("Continuando con el checkout")
        self.espera.until(EC.element_to_be_clickable(self.CONTINUAR)).click()

    def finalizar(self):
        log.info("Finalizando la compra")
        self.espera.until(EC.element_to_be_clickable(self.FINALIZAR)).click()

    def mensaje_final(self):
        return self.espera.until(
            EC.visibility_of_element_located(self.MENSAJE_FINAL)
        ).text