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

print("✅ Logged in successfully!")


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
name_input.send_keys("Tuffy2")
time.sleep(8)

#Step 7: Select Pet Breed

Select(wait.until(EC.element_to_be_clickable((By.ID, "petBreedId")))).select_by_visible_text("German Shepherd")
time.sleep(2)

# Step 8: Select Pet Species
Select(driver.find_element(By.ID, "petSpecies")).select_by_visible_text("Rabbit")
time.sleep(5)

# Step 9: Change Pet Breed again
Select(driver.find_element(By.ID, "petBreedId")).select_by_visible_text("Flemish Giant rabbit")
time.sleep(2)

#Step 10: Click radio button
radios = driver.find_elements(By.XPATH, "//span[@role='radio']")
for radio in radios:
    if radio.text.strip() == "Male":
        radio.click()
        break

#Step 11: Upload Image
file_input = driver.find_element(By.ID, "image")  # replace with the file input element
file_input.send_keys("/Users/hb/Downloads/tuffy.jpeg") 
time.sleep(2)

# Step 12: Click "Save and Continue" button

btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(normalize-space(.), 'Save and Continue')]")))
try:
    wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "button.bg-\\[\\#00000041\\].fixed")))
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(normalize-space(.), 'Save and Continue')]"))).click()
except Exception:
    # Fallback: JS click
    driver.execute_script("arguments[0].click();", btn)

    print("Pet Created successfully!")


# Step 13: Complete Pet Details
wait = WebDriverWait(driver, 30)

#Step 14: Enter "Coat/Fur Color" field
name_input = wait.until(EC.visibility_of_element_located((By.NAME, "color")))
name_input.send_keys("Blue")

#Step 15: Enter "Coat" field
wait = WebDriverWait(driver, 10)

name_input = wait.until(EC.visibility_of_element_located((By.NAME, "coat")))
name_input.send_keys("brownish")

#Step 16: Enter "Eye Color" field
wait = WebDriverWait(driver, 10)
name_input = wait.until(EC.visibility_of_element_located((By.NAME, "eyeColor")))
name_input.send_keys("Black")

#Step 17: Enter "Weight" field
wait = WebDriverWait(driver, 10)
name_input = wait.until(EC.visibility_of_element_located((By.NAME, "weight")))
name_input.send_keys("34kg")

#Step 18: Enter "Distinct Features" field
wait = WebDriverWait(driver, 10)
name_input = wait.until(EC.visibility_of_element_located((By.NAME, "distinctFeatures")))
name_input.send_keys("like to be clean")

#Step 19: Click "Save Profile" button
#wait = WebDriverWait(driver, 50)
time.sleep(10)
btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(normalize-space(.), 'Save Profile')]")))
try:
    wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "button.bg-\\[\\#00000041\\].fixed")))
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(normalize-space(.), 'Save Profile')]"))).click()
except Exception:
    # Fallback: JS click
    driver.execute_script("arguments[0].click();", btn)

#time.sleep(50)
print("Complete Pet Details Adeded successfully!")

time.sleep(20)
name_input = wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//input[@placeholder='Search by Pet Name']")
))
name_input.send_keys("tuffy2")


print("✅ Automation finished successfully!")

#driver.quit()
