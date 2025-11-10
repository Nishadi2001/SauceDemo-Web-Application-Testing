from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os

# Setup ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://www.saucedemo.com/")

wait = WebDriverWait(driver, 10)  # wait up to 10 seconds

# Login
wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Add first product to cart
wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".inventory_item .btn_inventory"))).click()

# Open cart
wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#shopping_cart_container a"))).click()

# Click checkout
wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

# Fill checkout info
wait.until(EC.presence_of_element_located((By.ID, "first-name"))).send_keys("Test")
driver.find_element(By.ID, "last-name").send_keys("User")
driver.find_element(By.ID, "postal-code").send_keys("12345")
driver.find_element(By.ID, "continue").click()

# Click Finish
wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()

# Verify order complete
try:
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "complete-header")))
    print("Checkout Test Passed ✅")
except:
    print("Checkout Test Failed ❌")

# Screenshot
os.makedirs("screenshots", exist_ok=True)
driver.save_screenshot("screenshots/checkout_result.png")
driver.quit()
