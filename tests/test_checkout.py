import time
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout(driver):
    # Login
    login = LoginPage(driver)
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()
    time.sleep(2)

    # Add to cart
    inventory = InventoryPage(driver)
    inventory.add_product_to_cart()
    inventory.go_to_cart()
    time.sleep(1)

    # Checkout
    cart = CartPage(driver)
    cart.click_checkout()
    time.sleep(1)

    checkout = CheckoutPage(driver)
    checkout.fill_details("John", "Doe", "12345")
    checkout.click_continue()
    time.sleep(1)
    checkout.click_finish()
    time.sleep(2)

    assert "Thank you for your order!" in driver.page_source
