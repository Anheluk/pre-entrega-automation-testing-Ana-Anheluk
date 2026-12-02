from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_cart(driver):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)
    nombre_producto = inventario.agregar_primer_producto()
    assert inventario.contador_carrito() == "1"

    inventario.ir_al_carrito()
    assert "cart" in driver.current_url

    carrito = CartPage(driver)
    assert carrito.cantidad_items() == 1
    assert carrito.nombre_primer_item() == nombre_producto