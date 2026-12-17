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
    ct24(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct24(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "riane" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://riane.ru/login.html"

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

    # 1. Email (фиксированный)
    try:
        email_input = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/form/table/tbody/tr[1]/td[2]/input")
        email_input.clear()
        email_input.send_keys("crokodilov.genad@yandex.ru")
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / riane.ru: {e}")
        pass

    # 2. Пароль (фиксированный)
    try:
        pass_input = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/form/table/tbody/tr[2]/td[2]/input")
        pass_input.clear()
        pass_input.send_keys("EpaBBR0Hdl")
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / riane.ru: {e}")
        pass

    # 3. Кнопка "Войти"
    try:
        login_btn = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/form/table/tbody/tr[3]/td[2]/input")
        login_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(3)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' / riane.ru: {e}")
        pass

    # 4. Кнопка "Подать объявление"
    try:
        add_btn = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div[1]/a")
        add_btn.click()
        print("Нажата кнопка 'Подать объявление'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Подать объявление' / riane.ru: {e}")
        pass

    # 5. Заголовок (название)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div/form/div[2]/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Заголовок заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле заголовок / riane.ru: {e}")
        pass

    # 6. Выбор региона
    try:
        region_select = Select(brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div/form/div[5]/select"))
        region_found = False
        for option in region_select.options:
            if cityr and cityr.lower() in option.text.lower():
                region_select.select_by_visible_text(option.text)
                region_found = True
                print(f"Выбран регион: {option.text}")
                break

        if not region_found:
            print(f"Регион '{cityr}' не найден, выбираем Москву")
            for option in region_select.options:
                if "Москва" in option.text:
                    region_select.select_by_visible_text(option.text)
                    print("Выбрана Москва")
                    break
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора региона / riane.ru: {e}")
        pass

    # 7. Выбор города (после выбора региона)
    try:
        city_select = Select(brow.find_element(By.XPATH, "//*[@id='resultcity']/select"))
        city_found = False
        for option in city_select.options:
            if city and city.lower() in option.text.lower():
                city_select.select_by_visible_text(option.text)
                city_found = True
                print(f"Выбран город: {option.text}")
                break

        if not city_found:
            print(f"Город '{city}' не найден, выбираем первый доступный")
            if len(city_select.options) > 1:
                city_select.select_by_index(1)
                print(f"Выбран первый город: {city_select.first_selected_option.text}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора города / riane.ru: {e}")
        pass

    # 8. Выбор категории (option[3])
    try:
        category1_select = Select(brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div/form/div[8]/select"))
        category1_select.select_by_index(3)
        print("Выбрана категория (option[3])")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор категории / riane.ru: {e}")
        pass

    # 9. Выбор подкатегории (option[12])
    try:
        category2_select = Select(brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div/form/div[11]/select"))
        category2_select.select_by_index(12)
        print("Выбрана подкатегория (option[12])")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор подкатегории / riane.ru: {e}")
        pass

    # 10. Выбор города из resultcat (option[1])
    try:
        city_result_select = Select(brow.find_element(By.XPATH, "//*[@id='resultcat']/select"))
        city_result_select.select_by_index(1)
        print("Выбран город из resultcat (option[1])")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор города из resultcat / riane.ru: {e}")
        pass

    # 11. Описание
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='text']")
        elem.clear()
        elem.send_keys(desc)
        print("Описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / riane.ru: {e}")
        pass

    # 12. Имя или название фирмы
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div/form/div[19]/input")
        elem.clear()
        elem.send_keys(fio)
        print("Имя/название фирмы заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / riane.ru: {e}")
        pass

    # 13. Цена (99)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div/form/div[22]/input")
        elem.clear()
        elem.send_keys("99")
        print("Цена заполнена: 99")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле цена / riane.ru: {e}")
        pass

    # 14. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]

        elem = brow.find_element(By.XPATH, "//*[@id='tel']")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / riane.ru: {e}")
        pass

    # 15. Контакты (адрес)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='contacts']")
        elem.clear()
        elem.send_keys(f"{city}, {street}, {home}")
        print("Контакты заполнены")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле контакты / riane.ru: {e}")
        pass

    # 16. URL сайта
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='content_block']/div[1]/div/div[2]/div/form/div[37]/input")
        elem.clear()
        elem.send_keys(url)
        print("URL сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле URL сайта / riane.ru: {e}")
        pass

    sleep(2)
    print("Готово / riane.ru")
    return 1