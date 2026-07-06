import pytest

from pages.inventory_page import InventoryPage
from utils.data_reader import read_products_json


@pytest.mark.ui
@pytest.mark.smoke
def test_inventory_page_shows_products(driver_logged):
    inventory_page = InventoryPage(driver_logged)

    assert inventory_page.get_title() == "Products"
    assert inventory_page.get_products_count() > 0


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize("product", read_products_json())
def test_add_product_to_cart(driver_logged, product):
    inventory_page = InventoryPage(driver_logged)

    inventory_page.add_product_to_cart(product["name"])

    assert inventory_page.get_cart_badge_text() == "1"