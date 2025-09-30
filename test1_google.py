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
driver.get("https://staging.therileyrooway.net/add-pet")
# To maximize the window
driver.maximize_window()

# Step 2:- Enter Credentials
email_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
email_input.send_keys("satyam.singh+2@hiddenbrains.in")
pwd_input = driver.find_element(By.NAME, "password")
pwd_input.send_keys("Test@1234")

# Step 4: Click Sign in button
#driver.find_element(By.XPATH, "//button[contains(normalize-space(.), 'Sign in')]").click()
driver.find_element(By.XPATH, "/html/body/main/section/div/div/div/div[2]/div/div[2]/form/div/div[4]/button").click()

# Step 5: Wait for Add Pet button
wait = WebDriverWait(driver,30)

btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(normalize-space(.), 'Add Pet')]")))
try:
    wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "button.bg-\\[\\#00000041\\].fixed")))
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(normalize-space(.), 'Add Pet')]"))).click()
except Exception:
    # Fallback: JS click
    driver.execute_script("arguments[0].click();", btn)

#Step 6: Enter "name" field
wait = WebDriverWait(driver, 20)
name_input = wait.until(EC.visibility_of_element_located((By.NAME, "name")))
name_input.send_keys("Tuffy4")
time.sleep(8)

file_input = driver.find_element(By.ID, "image")  # replace with the actual element's ID or XPath
#image_path = "/Users/hb/Pictures/1758278788058.png"  # Replace with your file path
#image_path = os.path.abspath(image_path)  # Convert to absolute path

# 5. Send the file path to the input
# 4. Send file path directly
file_input.send_keys("/Users/hb/Downloads/1758278788058.png")  # absolute path of the file

# Optional: wait and close
time.sleep(5)
driver.quit()