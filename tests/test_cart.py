import pytest

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.ui
@pytest.mark.regression
def test_add_product_and_validate_cart(driver_logged):
    product_name = "Sauce Labs Backpack"

    inventory_page = InventoryPage(driver_logged)
    inventory_page.add_product_to_cart(product_name)

    assert inventory_page.get_cart_badge_text() == "1"

    inventory_page.open_cart()

    cart_page = CartPage(driver_logged)

    assert cart_page.get_items_count() == 1
    assert cart_page.is_product_in_cart(product_name)