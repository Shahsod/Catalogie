import array as arr
from time import sleep
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
import os
import re

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct21(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct21(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "barahla" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://www.barahla.net/add"
    
    brow.set_page_load_timeout(30)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (30 сек). Продолжаем...")
        brow.execute_script("window.stop();")
        sleep(2)
    
    sleep(3)
    
    # Ожидание капчи с таймаутом 10 секунд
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
    
    # 1. Категория
    try:
        category_btn = brow.find_element(By.XPATH, "//*[@id='main']/div/div[2]/div/form/div/div/div/label[3]/span")
        category_btn.click()
        print("Выбрана категория")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: категория / barahla.net: {e}")
        pass
    
    # 2. Услуги
    try:
        services_btn = brow.find_element(By.XPATH, "//*[@id='main']/div/div[2]/div/form/div/div/span/div/label[4]/span")
        services_btn.click()
        print("Выбраны услуги")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: услуги / barahla.net: {e}")
        pass
    
    # 3. Здоровье и красота
    try:
        health_btn = brow.find_element(By.XPATH, "//*[@id='main']/div/div[2]/div/form/div/div/span/div[2]/label[4]/span")
        health_btn.click()
        print("Выбрано 'Здоровье и красота'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: здоровье и красота / barahla.net: {e}")
        pass
    
    # 4. Заголовок объявления (название клиники)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='new_title']")
        elem.clear()
        elem.send_keys(namecl)
        print("Заголовок объявления заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле заголовок / barahla.net: {e}")
        pass
    
    # 5. Выбор региона
    try:
        region_btn = brow.find_element(By.XPATH, "//*[@id='main']/div/div[2]/div/form/div[2]/div[5]/div[2]/div[1]/span/ul/li/div/span")
        region_btn.click()
        print("Открыт список регионов")
        sleep(2)
        
        # Ищем нужный регион
        region_found = False
        region_items = brow.find_elements(By.XPATH, "//ul[@class='dropdown-menu']/li/a")
        for item in region_items:
            item_text = item.text.strip()
            if cityr and cityr.lower() in item_text.lower():
                item.click()
                region_found = True
                print(f"Выбран регион: {item_text}")
                sleep(1)
                break
        
        if not region_found:
            print(f"Регион '{cityr}' не найден, выбираем 'Москва и Московская область'")
            for item in region_items:
                if "Москва" in item.text:
                    item.click()
                    print("Выбрана Москва и Московская область")
                    break
    except Exception as e:
        print(f"Ошибка выбора региона / barahla.net: {e}")
        pass
    
    # 6. Выбор города
    try:
        city_btn = brow.find_element(By.XPATH, "/html/body/div[2]/div[1]/div/div[2]/div/form/div[2]/div[5]/div[2]/div[2]/span/ul/li/div/span")
        city_btn.click()
        print("Открыт список городов")
        sleep(2)
        
        # Ищем нужный город
        city_found = False
        city_items = brow.find_elements(By.XPATH, "//ul[@class='dropdown-menu']/li/a")
        for item in city_items:
            item_text = item.text.strip()
            if city and city.lower() in item_text.lower():
                item.click()
                city_found = True
                print(f"Выбран город: {item_text}")
                sleep(1)
                break
        
        if not city_found:
            print(f"Город '{city}' не найден, выбираем первый доступный")
            city_items[0].click()
            print(f"Выбран первый город: {city_items[0].text.strip()}")
    except Exception as e:
        print(f"Ошибка выбора города / barahla.net: {e}")
        pass
    
    # 7. Адрес
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='new_places']")
        elem.clear()
        elem.send_keys(f"{city}, {street}, {home}")
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / barahla.net: {e}")
        pass
    
    # 8. Описание клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='new_content']")
        elem.clear()
        elem.send_keys(desc)
        print("Описание клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / barahla.net: {e}")
        pass
    
    # 9. Чекбокс
    try:
        checkbox = brow.find_element(By.XPATH, "//*[@id='main']/div/div[2]/div/form/div[2]/div[9]/label[2]")
        if not checkbox.is_selected():
            checkbox.click()
        print("Чекбокс выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс / barahla.net: {e}")
        pass
    
    # 10. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='femail']")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / barahla.net: {e}")
        pass
    
    # 11. Имя
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fname']")
        elem.clear()
        elem.send_keys(fio)
        print("Имя заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / barahla.net: {e}")
        pass
    
    # 12. Пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fpassword_new']")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / barahla.net: {e}")
        pass
    
    # 13. Повторить пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fpassword_repeat']")
        elem.clear()
        elem.send_keys(passw)
        print("Повтор пароля заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле повторить пароль / barahla.net: {e}")
        pass
    
    # 14. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        elem = brow.find_element(By.XPATH, "//*[@id='fphone']")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / barahla.net: {e}")
        pass
    
    sleep(2)
    print("Готово / barahla.net")
    return 1