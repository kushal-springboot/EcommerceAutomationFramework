from utilities.driver_factory import get_driver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_place_order():

    driver = get_driver()

    driver.get("https://www.saucedemo.com")

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product()

    cart = CartPage(driver)
    cart.open_cart()
    cart.checkout_product()

    checkout = CheckoutPage(driver)
    checkout.place_order()

    assert "checkout-complete" in driver.current_url

    driver.quit()