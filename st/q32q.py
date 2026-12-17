import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import os

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct4(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct4(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "fis" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://fis.ru/reg"
    
    brow.get(url=w)
    sleep(3)
    
    # Ожидание решения капчи (если появится)
    while True:
        try:
            if brow.find_element(By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"):
                print("⚠️ Капча! Жду решения...")
                WebDriverWait(brow, 999999).until(
                    EC.invisibility_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
                )
                print("✅ Капча решена! Обновляю страницу...")
                brow.refresh()
                sleep(3)
                break
        except:
            break
    
    # 1. Название компании/клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='name']")
        elem.clear()
        elem.send_keys(namecl)
        print("Название компании заполнено")
    except Exception as e:
        print(f"Ошибка: поле name / fis.ru: {e}")
        pass
    
    # 2. Выбор города из выпадающего списка
    try:
        city_select = Select(brow.find_element(By.XPATH, "//*[@id='city']"))
        
        found_city = False
        for option in city_select.options:
            if city and city.strip() in option.text:
                city_select.select_by_visible_text(option.text)
                found_city = True
                print(f"Выбран город: {option.text}")
                break
        
        if not found_city:
            print(f"Город '{city}' не найден в списке")
    except Exception as e:
        print(f"Ошибка выбора города / fis.ru: {e}")
        pass
    
    sleep(1)
    
    # 3. Улица, дом
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='address']")
        elem.clear()
        elem.send_keys(f"{street}, {home}")
        print("Адрес заполнен")
    except Exception as e:
        print(f"Ошибка: поле address / fis.ru: {e}")
        pass
    
    # 4. Телефон (разбиваем на 3 части)
    # Очищаем номер от лишних символов, оставляем только цифры
    import re
    clean_phone = re.sub(r'\D', '', numclinic)
    
    # Убираем 8 или +7 в начале, если есть
    if clean_phone.startswith('8'):
        clean_phone = clean_phone[1:]
    elif clean_phone.startswith('7'):
        clean_phone = clean_phone[1:]
    
    # Разбиваем: первая цифра, следующие 3, остальные
    if len(clean_phone) >= 4:
        part1 = clean_phone[0]  # первая цифра
        part2 = clean_phone[1:4]  # 3 цифры
        part3 = clean_phone[4:]  # остальные
    else:
        part1 = clean_phone[0] if len(clean_phone) > 0 else ""
        part2 = clean_phone[1:4] if len(clean_phone) > 1 else ""
        part3 = clean_phone[4:] if len(clean_phone) > 4 else ""
    
    try:
        # Поле 1 (первая цифра)
        elem1 = brow.find_element(By.XPATH, "//*[@id='phone_1_s1']")
        elem1.clear()
        elem1.send_keys(part1)
        
        # Поле 2 (3 цифры)
        elem2 = brow.find_element(By.XPATH, "//*[@id='phone_1_s2']")
        elem2.clear()
        elem2.send_keys(part2)
        
        # Поле 3 (остальные цифры)
        elem3 = brow.find_element(By.XPATH, "//*[@id='phone_1_s3']")
        elem3.clear()
        elem3.send_keys(part3)
        
        print(f"Телефон заполнен: {part1} ({part2}) {part3}")
    except Exception as e:
        print(f"Ошибка: поле телефона / fis.ru: {e}")
        pass
    
    # 5. Контактное лицо (ФИО)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fio']")
        elem.clear()
        elem.send_keys(fio)
        print("Контактное лицо заполнено")
    except Exception as e:
        print(f"Ошибка: поле fio / fis.ru: {e}")
        pass
    
    # 6. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='email']")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
    except Exception as e:
        print(f"Ошибка: поле email / fis.ru: {e}")
        pass
    
    # 7. Пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='pass']")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
    except Exception as e:
        print(f"Ошибка: поле pass / fis.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / fis.ru")
    return 1