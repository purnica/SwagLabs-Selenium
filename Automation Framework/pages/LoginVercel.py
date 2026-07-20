from selenium.webdriver.common.by import By
import time

class LoginVercel:
    def __init__(self,driver):
        self.driver = driver
        self.username = (By.ID, "username")
        self.password = (By.ID, "password")
        self.loginbtn = (By.XPATH, "//*[@id='loginForm']/button")

    def open_url(self, url):
        self.driver.get(url)
        time.sleep(2)

    def enter_username(self, username):
        self.driver.find_element(*self.username).send_keys(username)


    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.loginbtn).click()
        time.sleep(2)