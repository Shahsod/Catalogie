import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import re

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct8(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct8(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "orgi" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "http://orgi.biz/neworg"
    
    # Устанавливаем таймаут загрузки страницы 30 секунд
    brow.set_page_load_timeout(30)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (30 сек). Продолжаем...")
        brow.execute_script("window.stop();")
        sleep(2)
    
    sleep(3)
    
    # Ожидание капчи с таймаутом 10 секунд (если нет - идем дальше)
    try:
        WebDriverWait(brow, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
        )
        print("⚠️ Капча обнаружена! Ожидаем решения (максимум 60 сек)...")
        try:
            WebDriverWait(brow, 60).until(
                EC.invisibility_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
            )
            print("✅ Капча решена!")
            brow.refresh()
            sleep(3)
        except TimeoutException:
            print("⏱️ Таймаут ожидания капчи (60 сек). Продолжаем без решения...")
    except TimeoutException:
        print("Капча не обнаружена, продолжаем...")
    except Exception:
        pass
    
    # 1. Название клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='Name']")
        elem.clear()
        elem.send_keys(namecl)
        print("Название клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название клиники / orgi.biz: {e}")
        pass
    
    # 2. Выбор страны (Россия)
    try:
        country_dropdown = brow.find_element(By.XPATH, "//*[@id='createOrg']/form/span[2]/div[2]/div[1]")
        country_dropdown.click()
        sleep(1)
        russia_option = brow.find_element(By.XPATH, "//div[@data-value='31']")
        russia_option.click()
        print("Выбрана страна: Россия")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора страны / orgi.biz: {e}")
        pass
    
    # 3. Выбор области/края
    try:
        region_input = brow.find_element(By.XPATH, "//*[@id='createOrg']/form/span[4]/div[2]/div[1]/input")
        region_input.click()
        sleep(1)
        
        region_found = False
        region_options = brow.find_elements(By.XPATH, "//div[@class='selectize-dropdown-content']/div")
        for option in region_options:
            if cityr and cityr.lower() in option.text.lower():
                option.click()
                region_found = True
                print(f"Выбран регион: {option.text}")
                break
        
        if not region_found:
            print(f"Регион '{cityr}' не найден")
        sleep(2)
    except Exception as e:
        print(f"Ошибка выбора региона / orgi.biz: {e}")
        pass
    
    # 4. Выбор города
    try:
        city_input = brow.find_element(By.XPATH, "//*[@id='createOrg']/form/span[4]/div[2]/div[1]/input")
        city_input.click()
        sleep(1)
        
        city_found = False
        city_options = brow.find_elements(By.XPATH, "//div[@class='selectize-dropdown-content']/div")
        for option in city_options:
            if city and city.lower() in option.text.lower():
                option.click()
                city_found = True
                print(f"Выбран город: {option.text}")
                break
        
        if not city_found:
            print(f"Город '{city}' не найден")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора города / orgi.biz: {e}")
        pass
    
    # 5. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='Email']")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / orgi.biz: {e}")
        pass
    
    # 6. Пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='Pass']")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / orgi.biz: {e}")
        pass
    
    # 7. Повторить пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='Pass2']")
        elem.clear()
        elem.send_keys(passw)
        print("Повтор пароля заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле повторить пароль / orgi.biz: {e}")
        pass
    
    sleep(2)
    print("Готово / orgi.biz")
    return 1