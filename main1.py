from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.chrome.options import Options
import pickle
import os


options = Options()
options.add_argument("--window-size=1920,1080")
options.add_argument("--ignore-certificate-errors")
options.add_argument("--ignore-ssl-errors=yes")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
driver = webdriver.Chrome(options=options)

try:
    wait = WebDriverWait(driver, 15)
    driver.get("https://rusdate.net/search_advanced")
    time.sleep(5)

    driver.delete_all_cookies()
    cookies_path = os.path.join(os.getcwd(), 'cookies', 'cookies.pkl')
    if os.path.exists(cookies_path):
        with open(cookies_path, "rb") as f:
            cookies = pickle.load(f)


        for cookie in cookies:
            driver.add_cookie(cookie)
        driver.refresh()
        time.sleep(5)
    else:
        print("Cookies файл не найден.")


    submit_button = wait.until(EC.element_to_be_clickable((By.ID, "get_search_result")))
    submit_button.click()
    time.sleep(5)


    with open('profiles_data.txt', 'w', encoding='utf-8') as file:
        while True:
            member_links = wait.until(EC.presence_of_all_elements_located((By.NAME, 'member_link')))

            for i in range(len(member_links)):
                member_links = wait.until(EC.presence_of_all_elements_located((By.NAME, 'member_link')))
                member = member_links[i]

                driver.execute_script("arguments[0].scrollIntoView();", member)
                member.click()

                
                tabs = driver.window_handles[1]
                driver.switch_to.window(tabs)


                wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "profile_about_anketa_block")))
                profile_blocks = driver.find_elements(By.CLASS_NAME, "profile_about_anketa_block")
                

                profile_texts = [block.text for block in profile_blocks]
                file.write(f"Профиль {i+1}:\n")


                for text in profile_texts:
                    file.write(text + "\n")
                file.write("\n" + "-"*50 + "\n\n")


                driver.close()
                driver.switch_to.window(driver.window_handles[0])

                time.sleep(2)

except Exception as e:
    print(f"Произошла ошибка: {e}")

finally:
    driver.quit()