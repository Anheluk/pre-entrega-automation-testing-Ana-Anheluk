import logging
from selenium.webdriver.common.by import By

log = logging.getLogger(__name__)


class CartPage:
    ITEMS = (By.CLASS_NAME, "cart_item")
    NOMBRE = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def cantidad_items(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def nombre_primer_item(self):
        item = self.driver.find_elements(*self.ITEMS)[0]
        return item.find_element(*self.NOMBRE).text

    def ir_a_checkout(self):
        log.info("Yendo al checkout")
        self.driver.find_element(*self.CHECKOUT).click()