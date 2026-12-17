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
    ct23(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct23(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "meddesk" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://meddesk.ru/newadv/"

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

    # 1. Кнопка авторизации
    try:
        login_btn = brow.find_element(By.XPATH, "//*[@id='light_auth_site_link_enter']/span[2]")
        login_btn.click()
        print("Нажата кнопка авторизации")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка авторизации / meddesk.ru: {e}")
        pass

    # 2. Email (фиксированный)
    try:
        email_input = brow.find_element(By.XPATH, "//*[@id='light_auth_site_box_panel']/div/form/div[2]/span[2]/span/input")
        email_input.clear()
        email_input.send_keys("crokodilov.genad@yandex.ru")
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / meddesk.ru: {e}")
        pass

    # 3. Пароль (фиксированный)
    try:
        pass_input = brow.find_element(By.XPATH, "//*[@id='light_auth_site_box_panel']/div/form/div[3]/span[2]/span/input")
        pass_input.clear()
        pass_input.send_keys("EpaBBR0Hdl")
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / meddesk.ru: {e}")
        pass

    # 4. Кнопка "Войти"
    try:
        submit_btn = brow.find_element(By.XPATH, "//*[@id='light_auth_site_box_panel']/div/form/div[5]/input")
        submit_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(3)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' / meddesk.ru: {e}")
        pass

    # 5. Заголовок (название компании)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='div_form_new_advert']/div/form/div[2]/div[1]/div[2]/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Заголовок заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле заголовок / meddesk.ru: {e}")
        pass

    # 6. Первый выпадающий список (option[9])
    try:
        select1 = Select(brow.find_element(By.XPATH, "//*[@id='div_form_new_advert']/div/form/div[2]/div[2]/div[2]/select"))
        select1.select_by_index(8)
        print("Выбран первый пункт из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: первый выпадающий список / meddesk.ru: {e}")
        pass

    # 7. Второй выпадающий список (option[8])
    try:
        select2 = Select(brow.find_element(By.XPATH, "//*[@id='div_form_new_advert']/div/form/div[2]/div[3]/div[2]/select"))
        select2.select_by_index(7)
        print("Выбран второй пункт из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: второй выпадающий список / meddesk.ru: {e}")
        pass

    # 8. Описание
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='div_form_new_advert']/div/form/div[2]/div[5]/div[2]/textarea")
        elem.clear()
        elem.send_keys(desc)
        print("Описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / meddesk.ru: {e}")
        pass

    # 9. Цена (99)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='box_main_cost_form_create_adv']/div[2]/input")
        elem.clear()
        elem.send_keys("99")
        print("Цена заполнена: 99")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле цена / meddesk.ru: {e}")
        pass

    # 10. URL сайта
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='div_form_new_advert']/div/form/div[2]/div[8]/div[2]/input")
        elem.clear()
        elem.send_keys(url)
        print("URL сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле URL сайта / meddesk.ru: {e}")
        pass

    # 11. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]

        elem = brow.find_element(By.XPATH, "//*[@id='div_form_new_advert']/div/form/div[2]/div[11]/div[3]/div[2]/input")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / meddesk.ru: {e}")
        pass

    # 12. Чекбокс
    try:
        checkbox = brow.find_element(By.XPATH, "//*[@id='div_form_new_advert']/div/form/div[2]/div[12]/div[2]/div/label/input")
        if not checkbox.is_selected():
            checkbox.click()
        print("Чекбокс выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс / meddesk.ru: {e}")
        pass

    sleep(2)
    print("Готово / meddesk.ru")
    return 1