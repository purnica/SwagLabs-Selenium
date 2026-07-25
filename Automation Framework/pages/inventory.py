from selenium.webdriver.common.by import By
import time

class Inventory:
    def __init__(self, driver):
        self.driver = driver
        self.backpack = (By.ID,"add-to-cart-sauce-labs-backpack")
        self.bikelight = (By.ID, "add-to-cart-sauce-labs-bike-light")
        self.tshirt = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        self.cart = (By.XPATH, "//a[@class='shopping_cart_link']")

    def click_tshirt(self):
        self.driver.find_element(*self.tshirt).click()
        time.sleep(2)

    def click_bikelight(self):
        self.driver.find_element(*self.bikelight).click()
        time.sleep(2)

    def click_backpack(self):
        self.driver.find_element(*self.backpack).click()
        time.sleep(2)

    def click_cart(self):
        self.driver.find_element(*self.cart).click()
        time.sleep(3)