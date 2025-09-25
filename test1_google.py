import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Setup driver
driver = webdriver.Chrome()
driver.get("https://your-login-page.com")

# Open the CSV file
with open("logins.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        email = row["email"]
        password = row["password"]

        print(f"Testing login with {email} / {password}")

        # Find username & password fields and login button
        driver.find_element(By.ID, "username").clear()
        driver.find_element(By.ID, "username").send_keys(email)

        driver.find_element(By.ID, "password").clear()
        driver.find_element(By.ID, "password").send_keys(password)

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        # Example: wait for success OR error message
        try:
            WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "dashboard"))
            )
            print("✅ Login success")
        except:
            print("❌ Login failed")

        # (Optional) logout before next iteration
        # driver.find_element(By.ID, "logout").click()

driver.quit()
