from selenium import webdriver
from selenium.webdriver.common.by import By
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
   assert driver.find_element(By.ID, "login-button").is_displayed()
   obj1.enter_username("standard_user")
   obj1.enter_password("secret_sauce")
   obj1.click_login()

   # verify url
   assert "inventory" in driver.current_url, "Login failed"

   # Verify page title
   title = driver.find_element(By.XPATH, "//*[@id='header_container']/div[2]/span").text
   assert title == "Products"

   #verify if cart icon is displayed
   assert driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']").is_displayed()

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

   # Verify page title
   complete = driver.find_element(By.XPATH, "//*[@id='checkout_complete_container']/h2").text
   assert complete == "Thank you for your order!"
   
   print("Successfully Executed")
