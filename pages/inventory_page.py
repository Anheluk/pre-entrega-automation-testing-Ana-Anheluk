import logging
from selenium.webdriver.common.by import By

log = logging.getLogger(__name__)


class InventoryPage:
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE = (By.CLASS_NAME, "inventory_item_name")
    PRECIO = (By.CLASS_NAME, "inventory_item_price")
    BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    MENU = (By.ID, "react-burger-menu-btn")
    FILTRO = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        self.driver = driver

    def agregar_primer_producto(self):
        producto = self.driver.find_elements(*self.PRODUCTOS)[0]
        nombre = producto.find_element(*self.NOMBRE).text
        log.info("Agregando al carrito: %s", nombre)
        producto.find_element(By.TAG_NAME, "button").click()
        return nombre

    def contador_carrito(self):
        return self.driver.find_element(*self.BADGE).text

    def ir_al_carrito(self):
        log.info("Yendo al carrito")
        self.driver.find_element(*self.CARRITO).click()

    def titulo_pagina(self):
        return self.driver.title

    def cantidad_productos(self):
        return len(self.driver.find_elements(*self.PRODUCTOS))

    def nombre_primer_producto(self):
        producto = self.driver.find_elements(*self.PRODUCTOS)[0]
        return producto.find_element(*self.NOMBRE).text

    def precio_primer_producto(self):
        producto = self.driver.find_elements(*self.PRODUCTOS)[0]
        return producto.find_element(*self.PRECIO).text

    def menu_visible(self):
        return self.driver.find_element(*self.MENU).is_displayed()

    def filtro_visible(self):
        return self.driver.find_element(*self.FILTRO).is_displayed()