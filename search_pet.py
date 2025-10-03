from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver import ActionChains
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, NoSuchElementException
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 20)

# Step 1: Open URL
driver.get("https://dev.d2w9fns0u64a81.amplifyapp.com/sign-in")
# To maximize the window
driver.maximize_window()

# Step 2:- Enter Credentials
email_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
email_input.send_keys("satyam.singh+2@hiddenbrains.in")
pwd_input = driver.find_element(By.NAME, "password")
pwd_input.send_keys("Test@123")
wait = WebDriverWait(driver,30)
# Step 4: Click Sign in button
#driver.find_element(By.XPATH, "//button[contains(normalize-space(.), 'Sign in')]").click()
driver.find_element(By.XPATH, "/html/body/main/section/div/div/div/div[2]/div/div[2]/form/div/div[4]/button").click()

wait = WebDriverWait(driver, 20)
name_input = wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//input[@placeholder='Search by Pet Name']")
))
name_input.send_keys("Mira")

time.sleep(5)
driver.quit()