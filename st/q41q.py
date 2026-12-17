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
    ct14(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct14(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "portaluslug" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://portaluslug.ru/user/settings/company"
    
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
    
    # 1. Название компании
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='user_company_name']")
        elem.clear()
        elem.send_keys(namecl)
        print("Название компании заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название компании / portaluslug.ru: {e}")
        pass
    
    # 2. Сайт компании
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='user_company_website']")
        elem.clear()
        elem.send_keys(url)
        print("Сайт компании заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле сайт компании / portaluslug.ru: {e}")
        pass
    
    # 3. Адрес
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='user_company_address']")
        elem.clear()
        elem.send_keys(ciadress)
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / portaluslug.ru: {e}")
        pass
    
    # 4. Описание
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='user_company_description']")
        elem.clear()
        elem.send_keys(desc)
        print("Описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / portaluslug.ru: {e}")
        pass
    
    # 5. Город (автоподбор с выбором первого варианта)
    try:
        city_input = brow.find_element(By.XPATH, "//*[@id='js_user_city']")
        city_input.clear()
        city_input.send_keys(city)
        sleep(2)
        
        # Ждем появления выпадающего списка
        try:
            WebDriverWait(brow, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#js_user_city_listbox .tt-suggestion"))
            )
            # Выбираем первый вариант
            first_suggestion = brow.find_element(By.CSS_SELECTOR, "#js_user_city_listbox .tt-suggestion")
            first_suggestion.click()
            print(f"Выбран город: {city}")
        except:
            print("Город не найден в списке, введен как текст")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле город / portaluslug.ru: {e}")
        pass
    
    # 6. Выбор рубрики (категория 3072 - Другое в Красота и здоровье)
    try:
        # Кликаем по кнопке выбора категории
        category_btn = brow.find_element(By.XPATH, "//*[@id='js_categories']/span")
        category_btn.click()
        sleep(2)
        
        # Ждем загрузки модального окна
        try:
            WebDriverWait(brow, 5).until(
                EC.presence_of_element_located((By.ID, "modal-categories"))
            )
            # Выбираем категорию "Другое" (category_3072)
            category_option = brow.find_element(By.XPATH, "//*[@id='category_3072']/span")
            category_option.click()
            print("Выбрана категория: Другое (Красота и здоровье)")
            sleep(1)
        except:
            print("Ошибка при выборе категории в модальном окне")
    except Exception as e:
        print(f"Ошибка выбора рубрики / portaluslug.ru: {e}")
        pass
    
    # 7. Год основания (если не указан - 2014)
    try:
        year_select = Select(brow.find_element(By.XPATH, "//*[@id='user_company_year']"))
        
        # Проверяем, указан ли год в переменной, если нет - 2014
        if passw and passw.isdigit() and len(passw) == 4:
            year_value = passw
        else:
            year_value = "2014"
        
        # Ищем год в списке
        year_found = False
        for option in year_select.options:
            if option.text == year_value:
                year_select.select_by_visible_text(year_value)
                year_found = True
                print(f"Выбран год: {year_value}")
                break
        
        if not year_found:
            year_select.select_by_visible_text("2014")
            print("Год не найден, выбран 2014")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора года / portaluslug.ru: {e}")
        pass
    
    # 8. Загрузка логотипа (пропускаем, так как это файл)
    try:
        logo_input = brow.find_element(By.XPATH, "//*[@id='user_img_src']")
        print("Поле загрузки логотипа найдено (загрузка файла пропущена)")
    except Exception as e:
        print(f"Логотип не найден / portaluslug.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / portaluslug.ru")
    return 1