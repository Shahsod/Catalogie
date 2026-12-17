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
    ct11(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct11(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "objavka" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://objavka.ru/item/new/99"
    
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
    
    # 1. Выбор категории "Красота, здоровье"
    try:
        category_select = Select(brow.find_element(By.XPATH, "//*[@id='catId']"))
        category_select.select_by_value("126")
        print("Выбрана категория: Красота, здоровье")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора категории / objavka.ru: {e}")
        pass
    
    # 2. Название клиники (заголовок)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='titleru_RU']")
        elem.clear()
        elem.send_keys(namecl)
        print("Название клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название клиники / objavka.ru: {e}")
        pass
    
    # 3. Описание клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='descriptionru_RU']")
        elem.clear()
        elem.send_keys(desc)
        print("Описание клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание клиники / objavka.ru: {e}")
        pass
    
    # 4. Цена
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='price']")
        elem.clear()
        elem.send_keys("1")
        print("Цена заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле цена / objavka.ru: {e}")
        pass
    
    # 5. Загрузка логотипа (пропускаем)
    try:
        logo_btn = brow.find_element(By.XPATH, "//*[@id='restricted-fine-uploader']/div/div[2]/input")
        print("Кнопка загрузки логотипа найдена (загрузка файла пропущена)")
    except Exception as e:
        print(f"Логотип не найден / objavka.ru: {e}")
        pass
    
    # 6. Выбор страны (Россия)
    try:
        country_select = Select(brow.find_element(By.XPATH, "//*[@id='countryId']"))
        country_select.select_by_value("RU")
        print("Выбрана страна: Россия")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора страны / objavka.ru: {e}")
        pass
    
    # 7. Выбор области/региона
    try:
        region_select = Select(brow.find_element(By.XPATH, "//*[@id='regionId']"))
        
        region_found = False
        for option in region_select.options:
            if cityr and cityr.lower() in option.text.lower():
                region_select.select_by_visible_text(option.text)
                region_found = True
                print(f"Выбран регион: {option.text}")
                break
        
        if not region_found:
            print(f"Регион '{cityr}' не найден")
        sleep(2)
    except Exception as e:
        print(f"Ошибка выбора региона / objavka.ru: {e}")
        pass
    
    # 8. Выбор города
    try:
        city_select = Select(brow.find_element(By.XPATH, "//*[@id='cityId']"))
        
        city_found = False
        for option in city_select.options:
            if city and city.lower() in option.text.lower():
                city_select.select_by_visible_text(option.text)
                city_found = True
                print(f"Выбран город: {option.text}")
                break
        
        if not city_found:
            print(f"Город '{city}' не найден")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора города / objavka.ru: {e}")
        pass
    
    # 9. Район
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='cityArea']")
        elem.clear()
        elem.send_keys("Центральный")
        print("Район заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле район / objavka.ru: {e}")
        pass
    
    # 10. Адрес
    try:
        full_address = f"{street}, {home}"
        elem = brow.find_element(By.XPATH, "//*[@id='address']")
        elem.clear()
        elem.send_keys(full_address)
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / objavka.ru: {e}")
        pass
    
    # 11. Имя
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='contactName']")
        elem.clear()
        elem.send_keys(fio)
        print("Имя заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / objavka.ru: {e}")
        pass
    
    # 12. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='contactEmail']")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / objavka.ru: {e}")
        pass
    
    # 13. Чекбокс "Показывать email"
    try:
        show_email_checkbox = brow.find_element(By.XPATH, "//*[@id='showEmail']")
        if not show_email_checkbox.is_selected():
            show_email_checkbox.click()
        print("Чекбокс 'Показывать email' выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс showEmail / objavka.ru: {e}")
        pass
    
    # 14. Последний чекбокс
    try:
        last_checkbox = brow.find_element(By.XPATH, "//*[@id='item-post']/fieldset/div[10]/div[6]/label/input")
        if not last_checkbox.is_selected():
            last_checkbox.click()
        print("Последний чекбокс выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: последний чекбокс / objavka.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / objavka.ru")
    return 1