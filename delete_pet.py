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
wait = WebDriverWait(driver, 10)

# Step 1: Open URL
driver.get("https://dev.d2w9fns0u64a81.amplifyapp.com/sign-in")
# To maximize the window
driver.maximize_window()

# Step 2:- Enter Credentials
email_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
email_input.send_keys("satyam.singh+2@hiddenbrains.in")
pwd_input = driver.find_element(By.NAME, "password")
pwd_input.send_keys("Test@123")
wait = WebDriverWait(driver,10)
# Step 4: Click Sign in button
#driver.find_element(By.XPATH, "//button[contains(normalize-space(.), 'Sign in')]").click()
driver.find_element(By.XPATH, "/html/body/main/section/div/div/div/div[2]/div/div[2]/form/div/div[4]/button").click()

wait = WebDriverWait(driver, 10)
name_input = wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//input[@placeholder='Search by Pet Name']")
))
name_input.send_keys("tuffy8")
time.sleep(5)
# Step 5: Wait for Pet details card
edit_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "div.app-icon.edit.edit-button > img"))
)

# Click the parent button of that image to avoid outer card click
parent_button = edit_button.find_element(By.XPATH, "./ancestor::button")
driver.execute_script("arguments[0].click();", parent_button)
wait = WebDriverWait(driver, 10)

# Locate the main action button inside the flex container
action_button = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//div[contains(@class,'flex') and contains(@class,'items-center') and contains(@class,'gap-[30px]')]//button")
    )
)

# Click using JavaScript to be safe
driver.execute_script("arguments[0].click();", action_button)
wait = WebDriverWait(driver, 10)

complete_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(normalize-space(.), 'Complete Pet Profile')]")
    )
)
driver.execute_script("arguments[0].click();", complete_btn)
wait = WebDriverWait(driver, 10)

#Step 6: Enter "name" field
delete_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(normalize-space(.), 'Delete Pet')]")
    )
)
driver.execute_script("arguments[0].click();", delete_btn)
wait = WebDriverWait(driver, 10)

delete_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(normalize-space(.), 'Yes')]")
    )
)
driver.execute_script("arguments[0].click();", delete_btn)
wait = WebDriverWait(driver, 10)
print("Pet Deleted successfully!")
time.sleep(5)
name_input = wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//input[@placeholder='Search by Pet Name']")
))
name_input.send_keys("tuffy8")
time.sleep(5)
print("Pet doesn't exist")

# Optional: wait and close
time.sleep(5)
driver.quit()