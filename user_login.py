from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 20)

# Step 1: Open URL
driver.get("https://dev.d2w9fns0u64a81.amplifyapp.com/sign-in")
driver.maximize_window()

# Step 2: Email
email_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
email_input.send_keys("satyam.singh+2@hiddenbrains.in")

# Step 3: Password
pwd_input = driver.find_element(By.NAME, "password")
pwd_input.send_keys("Test@123")

# Step 4: Click Sign in button
driver.find_element(By.XPATH, "/html/body/main/section/div/div/div/div[2]/div/div[2]/form/div/div[4]/button").click()

time.sleep(25)
driver.quit()