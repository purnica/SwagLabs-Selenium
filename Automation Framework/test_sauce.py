from selenium import webdriver
import pytest
from pages.login import login
from pages.inventory import Inventory
from pages.cart import Cart
from pages.CheckoutInfo import CheckoutInfo
from pages.CheckoutOverview import CheckoutOverview

@pytest.fixture()

def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login(driver):
   obj1 = login(driver)
   obj1.open_url("https://www.saucedemo.com/")  
   obj1.enter_username("standard_user")
   obj1.enter_password("secret_sauce")
   obj1.click_login()
   assert "inventory" in driver.current_url, "Login failed"

   obj2 = Inventory(driver) 
   obj2.click_backpack()
   obj2.click_bikelight()
   obj2.click_tshirt()
   obj2.click_cart()
   assert "cart" in driver.current_url, "Failed Execution"

   obj3 = Cart(driver)
   obj3.click_carts()
   assert "checkout-step-one" in driver.current_url, "Failed Execution"

   obj4 = CheckoutInfo(driver)
   obj4.enter_firstname("Purnika")
   obj4.enter_lastname("Prajapati")
   obj4.enter_postalcode("123456")
   obj4.click_continuebtn()
   assert "checkout-step-two" in driver.current_url, "Failed"

   obj5 = CheckoutOverview(driver)
   obj5.click_finish()
   assert "checkout-complete" in driver.current_url, "Failed"
   
   print("Successfully Executed")