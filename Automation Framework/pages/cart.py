from selenium.webdriver.common.by import By
import time

class Cart:
    def __init__(self, driver):
        self.driver = driver
        self.carts = (By.ID, "checkout")

    def click_carts(self):
        self.driver.find_element(*self.carts).click()
        time.sleep(2)

        