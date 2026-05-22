import time
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_add_product_to_cart(driver):
    # Login
    login = LoginPage(driver)
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()
    time.sleep(2)

    # Add product
    inventory = InventoryPage(driver)
    inventory.add_product_to_cart()
    time.sleep(1)
    inventory.go_to_cart()
    time.sleep(1)

    assert "Sauce Labs Backpack" in driver.page_source
