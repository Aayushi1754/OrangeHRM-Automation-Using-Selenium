from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import matplotlib.pyplot as plt
import time

from add_employee import add
from search_employee import search
from delete_employee import delete
driver=webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
wait = WebDriverWait(driver, 20)
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='username']")))
user_name = driver.find_element(By.XPATH, "//input[@name='username']")
password = driver.find_element(By.XPATH, "//input[@name='password']")

user_name.send_keys("Admin")
time.sleep(1)
password.send_keys("admin123")
time.sleep(3)
login_button=driver.find_element(By.XPATH,"//button[@type='submit']")
login_button.click()
time.sleep(3)
while True:
    print("\n----ORANGE HRM EMPLOYEE AUTOMATION----\n")
    print(" 1: Add employee\n")
    print("2:Search employee\n")
    print("3: Delete Employee\n")
    choice=input("Enter your choice")
    if choice=='1':
        add(driver)
    elif choice=='2':
        search(driver)
    elif choice =='3':
        delete(driver)
    else:
        print("\n TASK COMPLETED")
driver.quit


