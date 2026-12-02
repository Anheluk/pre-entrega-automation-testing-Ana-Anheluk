import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_reader import leer_json


@pytest.mark.parametrize("datos", leer_json("checkout_data.json"))
def test_checkout_completo(driver, datos):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)
    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    carrito = CartPage(driver)
    carrito.ir_a_checkout()

    checkout = CheckoutPage(driver)
    checkout.completar_datos(datos["nombre"], datos["apellido"], datos["cp"])
    checkout.continuar()
    checkout.finalizar()

    assert "Thank you" in checkout.mensaje_final()