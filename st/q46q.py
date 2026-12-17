import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct1(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "bizly" in q or "5" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://bizly.ru/add/"
    
    try:
        brow.set_page_load_timeout(30)
        brow.get(url=w)
    except Exception as e:
        print(f"Ошибка загрузки bizly.ru: {e}")
        return 0
    
    sleep(5)
    
    # Ожидание решения капчи (если появится)
    while True:
        try:
            if brow.find_element(By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"):
                print("⚠️ Капча! Жду решения...")
                WebDriverWait(brow, 999999).until(
                    EC.invisibility_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
                )
                print("✅ Капча решена! Обновляю страницу...")
                brow.refresh()
                sleep(3)
                break
        except:
            break
    
    # 1. Название клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="companyaddrequest-name"]')
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: название клиники / bizly.ru")
        pass
    
    # 2. ВЫПАДАЮЩИЙ СПИСОК КАТЕГОРИИ (Select2)
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="w0"]/div/div/div[2]/div[2]/div[1]/div/div/span[1]/span[1]/span')
        zz.click()
        sleep(2)
        search_input = brow.find_element(By.CSS_SELECTOR, '.select2-search__field')
        search_input.clear()
        search_input.send_keys("Психотерапевтическая")
        sleep(1)
        first_option = brow.find_element(By.CSS_SELECTOR, '.select2-results__option--highlighted')
        first_option.click()
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор категории / bizly.ru: {e}")
        pass
    
    # 3. ВЫПАДАЮЩИЙ СПИСОК ГОРОДА (Select2)
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="w0"]/div/div/div[3]/div[2]/div[1]/span/span[1]/span')
        zz.click()
        sleep(2)
        search_input = brow.find_element(By.CSS_SELECTOR, '.select2-search__field')
        search_input.clear()
        search_input.send_keys(city)
        sleep(1)
        first_option = brow.find_element(By.CSS_SELECTOR, '.select2-results__option--highlighted')
        first_option.click()
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор города '{city}' / bizly.ru: {e}")
        pass
    
    # 4. Адрес (улица, дом)
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="companyaddrequest-street"]')
        zz.clear()
        zz.send_keys(f"{street}, {home}")
    except Exception:
        print("Ошибка: адрес / bizly.ru")
        pass
    
    # 5. Телефон
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="contactphone-0-value"]')
        zz.clear()
        zz.send_keys(numpl)
    except Exception:
        print("Ошибка: телефон / bizly.ru")
        pass
    
    # 6. Сайт
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="contactsite-0-value"]')
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: сайт / bizly.ru")
        pass
    
    # 7. Email
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="contactemail-0-value"]')
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email / bizly.ru")
        pass
    
    # 8. Режим работы
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="companyaddrequest-schedule"]')
        zz.clear()
        zz.send_keys(timework)
    except Exception:
        print("Ошибка: режим работы / bizly.ru")
        pass
    
    sleep(2)
    print("Готово")