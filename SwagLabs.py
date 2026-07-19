
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
time.sleep(2)

driver.maximize_window()
time.sleep(2)

# opening the formy webpage
url = "https://www.saucedemo.com/"
driver.get(url)
time.sleep(2)

uname = driver.find_element(By.ID,"user-name")
uname.send_keys("standard_user")

password = driver.find_element(By.ID,"password")
password.send_keys("secret_sauce")

loginbtn = driver.find_element(By.ID,"login-button").click()
time.sleep(3)

dropdown= driver.find_element(By.XPATH, "//*[@id='header_container']/div[2]/div/span/select")
select = Select(dropdown)
select.select_by_value("hilo")
time.sleep(2)


driver.execute_script("window.scrollBy(0,300);")
time.sleep(3)

# product open
product = driver.find_element(By.XPATH, "//*[@id='item_2_title_link']/div").click()
driver.implicitly_wait(5)

addtocart = driver.find_element(By.ID, "add-to-cart").click()
time.sleep(2)

back = driver.find_element(By.ID, "back-to-products").click()
time.sleep(3)

# back to the main page
cart = driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']/a").click()
time.sleep(3)

# checkout page opened
checkout = driver.find_element(By.ID, "remove-sauce-labs-onesie").click()
time.sleep(3)

firstname = driver.find_element(By.ID,"first-name")
lastname = driver.find_element(By.ID,"last-name")
postalcode = driver.find_element(By.ID,"postal-code")
time.sleep(2)
continnue = driver.find_element(By.ID, "continue")
time.sleep(3)

continnue = driver.find_element(By.ID, "finish")
time.sleep(3)


if "checkout-complete" in driver.current_url:
    print("successfully executing ------")

else:
    print("Unsuccessful")

time.sleep(3)
driver.quit()

