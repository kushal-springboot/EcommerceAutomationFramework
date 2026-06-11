from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_btn = (By.ID, "continue")
    finish_btn = (By.ID, "finish")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def place_order(self):

        self.wait.until(
            EC.visibility_of_element_located(self.first_name)
        ).send_keys("John")

        self.driver.find_element(*self.last_name).send_keys("Doe")
        self.driver.find_element(*self.postal_code).send_keys("560001")

        self.driver.find_element(*self.continue_btn).click()

        self.wait.until(
            EC.element_to_be_clickable(self.finish_btn)
        ).click()