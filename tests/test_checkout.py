import pytest
from utils.data_reader import leer_json

@pytest.mark.parametrize("datos", leer_json("checkout_data.json"))
def test_checkout_completo(login, datos):
    d = login
    d.find_element("id", "add-to-cart-sauce-labs-backpack").click()
    d.find_element("class name", "shopping_cart_link").click()
    d.find_element("id", "checkout").click()
    d.find_element("id", "first-name").send_keys(datos["nombre"])
    d.find_element("id", "last-name").send_keys(datos["apellido"])
    d.find_element("id", "postal-code").send_keys(datos["cp"])
    d.find_element("id", "continue").click()
    d.find_element("id", "finish").click()
    assert "Thank you" in d.find_element("class name", "complete-header").text