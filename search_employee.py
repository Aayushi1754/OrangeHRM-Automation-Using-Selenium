from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
def search(driver):
    pim_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, "//span[text()='PIM']")))
    pim_button.click()
    s_name=input("Enter name")
    search_name = driver.find_element(By.XPATH, "//label[text()='Employee Name']/following::input[1]")
    search_name.send_keys(s_name)
    submit_button=driver.find_element(By.XPATH,"//button[@type='submit']")
    submit_button.click()
    try:
        WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'oxd-table-card')]")))
        print("Employee found successfully!")
    except:
        print("Employee not found in the system.")

    time.sleep(3)
    return driver