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
    ct12(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct12(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "slando" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://www.slando.pro/registr/"
    
    brow.set_page_load_timeout(30)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (30 сек). Продолжаем...")
        brow.execute_script("window.stop();")
        sleep(2)
    
    sleep(3)
    
    # 0. Кнопка "Добавить объявление"
    try:
        add_btn = brow.find_element(By.XPATH, "//*[@id='content_page']/div[2]/div/div/div[1]/div[2]/div[2]/a/span")
        add_btn.click()
        print("Нажата кнопка 'Добавить объявление'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить объявление' / slando.pro: {e}")
        pass
    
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
    
    # 1. Чекбокс (тип аккаунта)
    try:
        checkbox1 = brow.find_element(By.XPATH, "//*[@id='bk_registr_user_type_account']/div[3]/label")
        if not checkbox1.is_selected():
            checkbox1.click()
        print("Чекбокс типа аккаунта выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс типа аккаунта / slando.pro: {e}")
        pass
    
    # 2. Имя
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='bk_registr_user_new_name']/div[2]/input")
        elem.clear()
        elem.send_keys(fio)
        print("Имя заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / slando.pro: {e}")
        pass
    
    # 3. Название компании
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='bk_registr_user_new_company_name']/div[2]/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Название компании заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название компании / slando.pro: {e}")
        pass
    
    # 4. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='bk_registr_user_new_email']/div[2]/input")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / slando.pro: {e}")
        pass
    
    # 5. Пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='bk_registr_user_new_password']/div[2]/input")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / slando.pro: {e}")
        pass
    
    # 6. Повторить пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='bk_registr_user_new_password_dubl']/div[2]/input")
        elem.clear()
        elem.send_keys(passw)
        print("Повтор пароля заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле повторить пароль / slando.pro: {e}")
        pass
    
    # 7. Чекбокс согласия
    try:
        consent_checkbox = brow.find_element(By.XPATH, "//*[@id='registr_add_on_consent']")
        if not consent_checkbox.is_selected():
            consent_checkbox.click()
        print("Чекбокс согласия выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс согласия / slando.pro: {e}")
        pass
    
    sleep(2)
    print("Готово / slando.pro")
    return 1