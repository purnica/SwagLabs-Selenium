from selenium.webdriver.common.by import By
import time

class CheckoutInfo:
    def __init__(self,driver):
        self.driver = driver
        self.firstname = (By.ID, "first-name")
        self.lastname = (By.ID, "last-name")
        self.postalcode = (By.ID, "postal-code")
        self.continuebtn = (By.ID, "continue")

    def enter_firstname(self, firstname):
        self.driver.find_element(*self.firstname).send_keys(firstname)
        time.sleep(1)

    def enter_lastname(self, lastname):
        self.driver.find_element(*self.lastname).send_keys(lastname)
        time.sleep(1)

    def enter_postalcode(self, postalcode):
        self.driver.find_element(*self.postalcode).send_keys(postalcode)
        time.sleep(1)

    def click_continuebtn(self):
        self.driver.find_element(*self.continuebtn).click()
        time.sleep(2)