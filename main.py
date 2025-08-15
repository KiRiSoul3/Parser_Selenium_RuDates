from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.chrome.options import Options
import pickle
import os

# Настройки для драйвера
options = Options()
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(options=options)

driver.get("https://rusdate.net/login")

LOGIN = driver.find_element(By.ID, "username")
PASSWORD = driver.find_element(By.NAME, "password")
SUBMIT = driver.find_element(By.CLASS_NAME, "input_find_b")

LOGIN.send_keys("UR LOGIN")
PASSWORD.send_keys("UR PASSWORD")
SUBMIT.click()

time.sleep(50)


pickle.dump(driver.get_cookies(), open(os.getcwd()+"/cookies/cookies.pkl", "wb"))
