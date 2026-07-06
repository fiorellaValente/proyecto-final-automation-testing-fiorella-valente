import pytest

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.ui
@pytest.mark.e2e
def test_complete_checkout(driver_logged):

    inventory = InventoryPage(driver_logged)

    inventory.add_product_to_cart("Sauce Labs Backpack")

    inventory.open_cart()

    cart = CartPage(driver_logged)

    cart.click_checkout()

    checkout = CheckoutPage(driver_logged)

    checkout.complete_purchase(
        "Fiorella",
        "Valente",
        "1900"
    )

    assert checkout.get_complete_message() == "Thank you for your order!"