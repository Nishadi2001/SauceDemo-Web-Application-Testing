from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://www.saucedemo.com/")

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Add first product to cart
driver.find_element(By.CSS_SELECTOR, ".inventory_item .btn_inventory").click()

# Open cart
driver.find_element(By.CSS_SELECTOR, "#shopping_cart_container a").click()

# Check if item is present
try:
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CLASS_NAME, "cart_item"))
    )
    print("Add to Cart Test Passed ✅")
except:
    print("Add to Cart Test Failed ❌")

# Screenshot
os.makedirs("screenshots", exist_ok=True)
driver.save_screenshot("screenshots/add_to_cart_result.png")
driver.quit()
