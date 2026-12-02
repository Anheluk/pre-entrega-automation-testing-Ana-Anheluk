from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_inventory(driver):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)

    assert inventario.titulo_pagina() == "Swag Labs"
    assert inventario.cantidad_productos() > 0
    assert inventario.nombre_primer_producto() == "Sauce Labs Backpack"
    assert inventario.precio_primer_producto() == "$29.99"
    assert inventario.menu_visible()
    assert inventario.filtro_visible()