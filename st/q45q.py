import array as arr
from time import sleep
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
    ct19(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct19(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "zoon" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://zoon.ru/"
    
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
    
    # 1. Кнопка "Добавить организацию"
    try:
        add_btn = brow.find_element(By.XPATH, "//*[@id='header']/div[1]/div[4]/a")
        add_btn.click()
        print("Нажата кнопка 'Добавить организацию'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить организацию' / zoon.ru: {e}")
        pass
    
    # 2. Выбор города
    try:
        city_btn = brow.find_element(By.XPATH, "//*[@id='newpoint']/form/div[2]/div[1]/div/div[1]/label[1]")
        city_btn.click()
        print("Открыт список городов")
        sleep(2)
        
        # Ищем нужный город
        city_found = False
        city_items = brow.find_elements(By.XPATH, "//div[@class='z-select__options-container']//div[@class='z-select__option']")
        for item in city_items:
            item_text = item.text.strip()
            if city and city.lower() in item_text.lower():
                item.click()
                city_found = True
                print(f"Выбран город: {item_text}")
                sleep(1)
                break
        
        if not city_found:
            print(f"Город '{city}' не найден, выбираем Москву")
            # Пробуем выбрать Москву по умолчанию
            for item in city_items:
                if "Москва" in item.text:
                    item.click()
                    print("Выбрана Москва (по умолчанию)")
                    break
    except Exception as e:
        print(f"Ошибка выбора города / zoon.ru: {e}")
        pass
    
    # 3. Выбор категории
    try:
        category_btn = brow.find_element(By.XPATH, "//*[@id='z-select-multiple-3']")
        category_btn.click()
        print("Открыт список категорий")
        sleep(2)
        
        # Ищем категорию "Медицинские центры"
        category_found = False
        category_items = brow.find_elements(By.XPATH, "//div[@class='z-select-multiple__options-container']//span[@class='z-checkbox__text']")
        for item in category_items:
            item_text = item.text.strip()
            if "Медицинские центры" in item_text:
                item.click()
                category_found = True
                print(f"Выбрана категория: {item_text}")
                sleep(1)
                break
        
        if not category_found:
            print("Категория 'Медицинские центры' не найдена")
            # Закрываем список категорий
            category_btn.click()
    except Exception as e:
        print(f"Ошибка выбора категории / zoon.ru: {e}")
        pass
    
    # 4. Название
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='newpoint']/form/div[2]/div[2]/div/div[1]/label/div/div/div/span[1]")
        elem.clear()
        elem.send_keys(namecl)
        print("Название заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название / zoon.ru: {e}")
        pass
    
    # 5. Адрес
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='v-2']")
        elem.clear()
        elem.send_keys(f"{city}, {street}, {home}")
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / zoon.ru: {e}")
        pass
    
    # 6. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        elem = brow.find_element(By.XPATH, "//*[@id='v-3']")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / zoon.ru: {e}")
        pass
    
    # 7. URL сайта
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='v-4']")
        elem.clear()
        elem.send_keys(url)
        print("URL сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле URL сайта / zoon.ru: {e}")
        pass
    
    # 8. Полное описание
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='v-5']")
        elem.clear()
        elem.send_keys(desc)
        print("Полное описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле полное описание / zoon.ru: {e}")
        pass
    
    # 9. Email регистрирующего
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='v-6']")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / zoon.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / zoon.ru")
    return 1