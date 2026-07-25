from selenium import webdriver
import pytest
from pages.login import login
import random
# from pages.inventory import inventory
# import time

@pytest.fixture()

# def driver():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()

# use multiple parameter to enter into the login and test
@pytest.mark.parametrize("username,password", [
       ("standard_user", "secret_sauce"), 
       ("invalid_user", "secret_sauce"), 
       ("wrong_user", "password") 
])


# credintial_lists= [
#     ("standard_user", "secret_sauce"), 
#     ("invalid_user", "secret_sauce"), 
#     ("wrong_user", "password")
# ]

# username, password = random.choice(credintial_lists)

def test_login(driver, username, password):
    obj = login(driver)
    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username(username)
    obj.enter_password(password)
    obj.click_login()

    # or creating the inventory class obj
    # objj = inventory(driver)
    # objj.click_backpack()
    # objj.click_bikelight()
    # objj.click_cart()

    assert "inventory" in driver.current_url, f"Login failed for {username} and {password}"
    # assert "inventory" in driver.current_url, "Login failed!"

   