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
    ct16(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct16(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "rusbic" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://bb.rusbic.ru/"
    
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
    
    # 1. Выбор города из списка
    try:
        city_found = False
        all_links = brow.find_elements(By.TAG_NAME, "a")
        for link in all_links:
            link_text = link.text.strip()
            if city and city.lower() == link_text.lower():
                brow.execute_script("arguments[0].scrollIntoView(true);", link)
                sleep(0.5)
                link.click()
                city_found = True
                print(f"Выбран город: {link_text}")
                break
        
        if not city_found:
            print(f"Город '{city}' не найден, выбираем Москву")
            moscow_link = brow.find_element(By.XPATH, "//a[contains(text(), 'Москва')]")
            moscow_link.click()
            print("Выбрана Москва")
        
        sleep(3)
    except Exception as e:
        print(f"Ошибка выбора города / bb.rusbic.ru: {e}")
        pass
    
    # 2. Кнопка "Услуги"
    try:
        services_btn = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/table[1]/tbody/tr[1]/td[4]/div/a[1]")
        brow.execute_script("arguments[0].scrollIntoView(true);", services_btn)
        sleep(0.5)
        services_btn.click()
        print("Нажата кнопка 'Услуги'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Услуги' / bb.rusbic.ru: {e}")
        pass
    
    # 3. Кнопка "Подать объявление >>"
    try:
        add_ad_btn = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/table[2]/tbody/tr/td[2]/a/span")
        brow.execute_script("arguments[0].scrollIntoView(true);", add_ad_btn)
        sleep(0.5)
        add_ad_btn.click()
        print("Нажата кнопка 'Подать объявление >>'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Подать объявление' / bb.rusbic.ru: {e}")
        pass
    
    # 4. Чекбокс "Медицинские услуги"
    try:
        medical_checkbox = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/input[5]")
        brow.execute_script("arguments[0].scrollIntoView(true);", medical_checkbox)
        sleep(0.5)
        if not medical_checkbox.is_selected():
            medical_checkbox.click()
        print("Выбран чекбокс 'Медицинские услуги'")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс 'Медицинские услуги' / bb.rusbic.ru: {e}")
        pass
    
    # 5. Кнопка "Подать объявление" (после выбора категории)
    try:
        submit_btn = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/input[19]")
        brow.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
        sleep(0.5)
        submit_btn.click()
        print("Нажата кнопка 'Подать объявление' (выбор категории)")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Подать объявление' (категория) / bb.rusbic.ru: {e}")
        pass
    
    # 6. Наименование услуги
    try:
        name_input = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[1]/textarea[1]")
        brow.execute_script("arguments[0].scrollIntoView(true);", name_input)
        sleep(0.5)
        name_input.clear()
        name_input.send_keys(namecl)
        print("Наименование услуги заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле наименование услуги / bb.rusbic.ru: {e}")
        pass
    
    # 7. Текст объявления
    try:
        desc_input = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[1]/textarea[2]")
        brow.execute_script("arguments[0].scrollIntoView(true);", desc_input)
        sleep(0.5)
        desc_input.clear()
        desc_input.send_keys(desc)
        print("Текст объявления заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле текст объявления / bb.rusbic.ru: {e}")
        pass
    
    # 8. Имя
    try:
        name_input = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[1]/input[1]")
        brow.execute_script("arguments[0].scrollIntoView(true);", name_input)
        sleep(0.5)
        name_input.clear()
        name_input.send_keys(fio)
        print("Имя заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / bb.rusbic.ru: {e}")
        pass
    
    # 9. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        phone_input = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[1]/input[2]")
        brow.execute_script("arguments[0].scrollIntoView(true);", phone_input)
        sleep(0.5)
        phone_input.clear()
        phone_input.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / bb.rusbic.ru: {e}")
        pass
    
    # 10. Email
    try:
        email_input = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[1]/input[3]")
        brow.execute_script("arguments[0].scrollIntoView(true);", email_input)
        sleep(0.5)
        email_input.clear()
        email_input.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / bb.rusbic.ru: {e}")
        pass
    
    # 11. Чекбокс "Предлагаю услуги"
    try:
        offer_checkbox = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[2]/table/tbody/tr/td[1]/input[3]")
        brow.execute_script("arguments[0].scrollIntoView(true);", offer_checkbox)
        sleep(0.5)
        if not offer_checkbox.is_selected():
            offer_checkbox.click()
        print("Выбран чекбокс 'Предлагаю услуги'")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс 'Предлагаю услуги' / bb.rusbic.ru: {e}")
        pass
    
    # 12. Кнопка "Выбрать картинку" (пропускаем)
    try:
        image_btn = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[2]/input[4]")
        print("Кнопка выбора картинки найдена (загрузка файла пропущена)")
    except Exception as e:
        print(f"Кнопка картинки не найдена / bb.rusbic.ru: {e}")
        pass
    
    # 13. Адрес (улица, дом)
    try:
        address_input = brow.find_element(By.XPATH, "/html/body/center/center/table[1]/tbody/tr/td[1]/form/table[2]/tbody/tr/td/table/tbody/tr/td[2]/input[7]")
        brow.execute_script("arguments[0].scrollIntoView(true);", address_input)
        sleep(0.5)
        address_input.clear()
        address_input.send_keys(f"{street}, {home}")
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / bb.rusbic.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / bb.rusbic.ru")
    return 1