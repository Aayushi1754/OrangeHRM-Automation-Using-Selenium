from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def add(driver):
         name=input("Enter the username")
         middlename=input("Enter the middle name")
         lastname=input("Enter the last name")
         employeeid=int(input("enter id"))
         pim_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, "//span[text()='PIM']")))
         pim_button.click()
         add_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Add']")))
         add_button.click()
         first_name=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH,"//input[@name='firstName']")))
         first_name.send_keys(name)
         middle_name = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//input[@name='middleName']")))
         middle_name.send_keys(middlename)
         last_name=driver.find_element(By.XPATH,"//input[@name='lastName']")
         last_name.send_keys(lastname)
         employee_id = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//div[@class='oxd-input-group oxd-input-field-bottom-space']//input[@class='oxd-input oxd-input--active']")))
         employee_id.clear()
         employee_id.send_keys(str(employeeid))
         save_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Save')]")))
         save_button.click()
         time.sleep(5)
         print("Employee is added succesfully")
         return driver