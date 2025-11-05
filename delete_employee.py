from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
def delete(driver):
    s_name=input("Enter name to be deleted")
    pim_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, "//span[text()='PIM']")))
    pim_button.click()
    search_name = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Type for hints...']")))
    search_name.send_keys(s_name)
    time.sleep(3)
    submit_button=driver.find_element(By.XPATH,"//button[@type='submit']")
    submit_button.click()
    time.sleep(3)
    try:
        employee_row = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'oxd-table-card')]")))
        del_button=driver.find_element(By.XPATH,"(//button[contains(@class,'oxd-icon')])[1]")
        del_button.click()
        time.sleep(3)
        yes_del = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Yes, Delete']")))
        yes_del.click()
        print("Employee deleted succesfully")
        time.sleep(5)
    except:
        print("Employee not found")
    return driver