import time
from pages.login_page import LoginPage

def test_login_valid(driver):
    login = LoginPage(driver)
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()
    time.sleep(2)
    assert "inventory.html" in driver.current_url
