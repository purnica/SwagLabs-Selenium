from selenium import webdriver
import pytest
from pages.LoginVercel import LoginVercel

@pytest.fixture()

def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login(driver):
   obj1 = LoginVercel(driver)
   obj1.open_url("https://sagar-test-qa.vercel.app/")  
   obj1.enter_username("Purnica")
   obj1.enter_password("123")
   obj1.click_login()
   