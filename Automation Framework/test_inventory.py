from selenium import webdriver
import pytest
from pages.login import login
from pages.inventory import Inventory

@pytest.fixture()

def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_inventory(driver):
    obj = login(driver)
    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username("standard_user")
    obj.enter_password("secret_sauce")
    obj.click_login()

    objj = Inventory(driver)
    objj.click_backpack()
    objj.click_bikelight()
    objj.click_tshirt()
    objj.click_cart()
