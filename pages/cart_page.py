from selenium.webdriver.common.by import By
import time

class CartPage:

    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    checkout = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()
        time.sleep(3)

    def checkout_product(self):
        self.driver.find_element(*self.checkout).click()