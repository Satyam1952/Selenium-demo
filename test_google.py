from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 20)

try:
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

    # Step 5: Wait for Add Pet button
    # Wait for any overlay/backdrop to disappear
    #wait.until(EC.invisibility_of_element_located(
    #    (By.CSS_SELECTOR, "button.bg-[#00000041]")
    #))

    # Now click Add Pet
    #from selenium.webdriver.common.by import By
    #from selenium.webdriver.support.ui import WebDriverWait
    #from selenium.webdriver.support import expected_conditions as EC

    #wait = WebDriverWait(driver, 10)

    # Wait until overlay goes away
    #wait.until(EC.invisibility_of_element_located(
    #    (By.XPATH, "//button[contains(@class, 'bg-[#00000041]') and contains(@class, 'fixed')]")
    #))


    # Now click Add Pet
    #add_pet_btn = wait.until(EC.element_to_be_clickable(
    #    (By.XPATH, "//button[.//text()[contains(.,'Add Pet')]]")
    #))
    #add_pet_btn.click()


    # Step 6: Enter "name" field
    #name_input = wait.until(EC.visibility_of_element_located((By.NAME, "name")))
    #name_input.send_keys("test")

    # Step 7: Select Pet Breed
    #Select(wait.until(EC.element_to_be_clickable((By.ID, "petBreedId")))).select_by_visible_text("German Shepherd")

    # Step 8: Select Pet Species
    #Select(driver.find_element(By.ID, "petSpecies")).select_by_visible_text("Rabbit")

    # Step 9: Change Pet Breed again
    #Select(driver.find_element(By.ID, "petBreedId")).select_by_visible_text("Flemish Giant rabbit")

    # Step 10: Click radio button
    #driver.find_element(By.ID, "headlessui-radio-:r1d:").click()

    # Step 11: Update & Continue
    #driver.find_element(By.NAME, "updateAndContinue").click()

    # Step 12: Final button
    #driver.find_element(By.XPATH, "/html/body/main/section/section/div[2]/div/div[2]/div/form/div[11]/button").click()

    print("✅ Automation finished successfully!")
finally:
    # Brief pause to observe the last state, then close the browser
    time.sleep(2)
    driver.quit()
