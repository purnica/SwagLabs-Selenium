from selenium.webdriver.common.by import By
import time

class CheckoutOverview:
    def __init__(self, driver):
        self.driver = driver
        self.finish = (By.ID, "finish")

    def click_finish(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        self.driver.find_element(*self.finish).click()
        time.sleep(2)