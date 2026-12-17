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
    ct10(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct10(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "informru" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://informru.ru/"
    
    brow.set_page_load_timeout(60)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (60 сек). Пробуем еще раз...")
        try:
            brow.get(url=w)
            print("Страница загружена со второй попытки")
        except TimeoutException:
            print("❌ Сайт informru.ru недоступен, пропускаем...")
            return 0
    
    sleep(3)
    
    # Ожидание решения капчи (если появится)
    try:
        WebDriverWait(brow, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
        )
        print("⚠️ Капча! Жду решения (максимум 60 сек)...")
        WebDriverWait(brow, 60).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
        )
        print("✅ Капча решена!")
        brow.refresh()
        sleep(3)
    except TimeoutException:
        print("Капча не обнаружена или таймаут, продолжаем...")
    except Exception:
        pass
    
    # 1. Кнопка "Добавить объявление" (на главной)
    try:
        add_btn = brow.find_element(By.XPATH, "/html/body/div[1]/div/header/div[1]/div/div[2]/a[2]")
        add_btn.click()
        print("Нажата кнопка 'Добавить объявление'")
        sleep(3)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить объявление' / informru.ru: {e}")
        # Пробуем альтернативный путь
        try:
            add_btn = brow.find_element(By.XPATH, "//a[contains(text(), 'Подать объявление')]")
            add_btn.click()
            print("Нажата кнопка 'Подать объявление' (альтернативный)")
            sleep(3)
        except:
            pass
    
    # 2. Выбор категории (select_1)
    try:
        category_select = Select(brow.find_element(By.ID, "select_1"))
        category_select.select_by_value("121")  # Услуги
        print("Выбрана категория: Услуги")
        sleep(2)
    except Exception as e:
        print(f"Ошибка выбора категории / informru.ru: {e}")
        pass
    
    # 3. Выбор подкатегории (select_2)
    try:
        subcategory_select = Select(brow.find_element(By.ID, "select_2"))
        subcategory_select.select_by_value("126")  # Красота, здоровье
        print("Выбрана подкатегория: Красота, здоровье")
        sleep(2)
    except Exception as e:
        print(f"Ошибка выбора подкатегории / informru.ru: {e}")
        pass
    
    # 4. Заголовок
    try:
        elem = brow.find_element(By.ID, "titleru_RU")
        elem.clear()
        elem.send_keys(namecl)
        print("Заголовок заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле заголовок / informru.ru: {e}")
        pass
    
    # 5. Описание
    try:
        elem = brow.find_element(By.ID, "descriptionru_RU")
        elem.clear()
        elem.send_keys(desc)
        print("Описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / informru.ru: {e}")
        pass
    
    # 6. Цена
    try:
        elem = brow.find_element(By.ID, "price")
        elem.clear()
        elem.send_keys("1")
        print("Цена заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле цена / informru.ru: {e}")
        pass
    
    # 7. Выбор региона (select2 - regionId)
    try:
        region_select = Select(brow.find_element(By.ID, "regionId"))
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
        print(f"Ошибка выбора региона / informru.ru: {e}")
        pass
    
    # 8. Выбор города (select2 - cityId)
    try:
        city_select = Select(brow.find_element(By.ID, "cityId"))
        city_found = False
        for option in city_select.options:
            if city and city.lower() in option.text.lower():
                city_select.select_by_visible_text(option.text)
                city_found = True
                print(f"Выбран город: {option.text}")
                break
        
        if not city_found:
            print(f"Город '{city}' не найден")
        sleep(2)
    except Exception as e:
        print(f"Ошибка выбора города / informru.ru: {e}")
        pass
    
    # 9. Район
    try:
        elem = brow.find_element(By.ID, "cityArea")
        elem.clear()
        elem.send_keys("Центральный")
        print("Район заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле район / informru.ru: {e}")
        pass
    
    # 10. Адрес
    try:
        elem = brow.find_element(By.ID, "address")
        elem.clear()
        elem.send_keys(f"{street}, {home}")
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / informru.ru: {e}")
        pass
    
    # 11. Имя
    try:
        elem = brow.find_element(By.ID, "contactName")
        elem.clear()
        elem.send_keys(fio)
        print("Имя заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / informru.ru: {e}")
        pass
    
    # 12. Email
    try:
        elem = brow.find_element(By.ID, "contactEmail")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / informru.ru: {e}")
        pass
    
    # 13. Чекбокс "Показывать email"
    try:
        email_show = brow.find_element(By.ID, "email-show")
        if not email_show.is_selected():
            email_show.click()
        print("Чекбокс 'Показывать email' выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс email-show / informru.ru: {e}")
        pass
    
    # 14. Кнопка "Опубликовать"
    try:
        submit_btn = brow.find_element(By.XPATH, "//button[@type='submit'][contains(text(), 'Опубликовать')]")
        submit_btn.click()
        print("Нажата кнопка 'Опубликовать'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Опубликовать' / informru.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / informru.ru")
    return 1