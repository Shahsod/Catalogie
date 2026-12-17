import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct1(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "gde.ru" in q or "30" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://gde.ru/post"
    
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
    
    # 1. Email
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="Users_email"]')
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email / gde.ru")
        pass
    
    # 2. Имя пользователя
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="AInfoForm_contact_person"]')
        zz.clear()
        zz.send_keys(fio)
    except Exception:
        print("Ошибка: имя пользователя / gde.ru")
        pass
    
    # 3. Телефон пользователя
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="AInfoForm_phone"]')
        zz.clear()
        zz.send_keys(numpl)
    except Exception:
        print("Ошибка: телефон пользователя / gde.ru")
        pass
    
    # 4. Первый чекбокс
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="post_form"]/fieldset/div[4]/div/div')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: первый чекбокс / gde.ru")
        pass
    
    # 5. Заголовок, название клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="AInfoForm_title"]')
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: заголовок / gde.ru")
        pass
    
    # 6. Выпадающий список категорий
    try:
        brow.find_element(By.XPATH, '//*[@id="section"]').click()
        sleep(1)
        brow.find_element(By.XPATH, '//*[@id="section"]/option[15]').click()
        sleep(1)
    except Exception:
        print("Ошибка: выбор категории / gde.ru")
        pass
    
    # 7. Выпадающий список подкатегорий
    try:
        brow.find_element(By.XPATH, '//*[@id="ui-id-17-button"]').click()
        sleep(1)
        brow.find_element(By.XPATH, '//*[@id="ui-id-24"]').click()
    except Exception:
        print("Ошибка: выбор подкатегории / gde.ru")
        pass
    
    # 8. Выпадающий список региона
    try:
        brow.find_element(By.XPATH, '//*[@id="Region-button"]').click()
        sleep(1)
        region_option = brow.find_element(By.XPATH, f'//li[contains(@class, "ui-menu-item")]/div[contains(text(), "{cityr}")]')
        region_option.click()
        sleep(1)
    except Exception:
        print(f"Ошибка: выбор региона '{cityr}' / gde.ru")
        pass
    
    # 9. Выпадающий список городов
    try:
        brow.find_element(By.XPATH, '//*[@id="Geo-button"]').click()
        sleep(1)
        city_option = brow.find_element(By.XPATH, f'//li[contains(@class, "ui-menu-item")]/div[contains(text(), "{city}")]')
        city_option.click()
        sleep(1)
    except Exception:
        print(f"Ошибка: выбор города '{city}' / gde.ru")
        pass
    
    # 10. Выпадающий список района
    try:
        if cityr and cityr.strip():
            brow.find_element(By.XPATH, '//*[@id="District"]').click()
            sleep(0.5)
            district_option = brow.find_element(By.XPATH, f'//*[@id="District"]/option[contains(text(), "{cityr}")]')
            district_option.click()
    except Exception:
        print("Ошибка: выбор района / gde.ru")
        pass
    
    # 11. Описание клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="AInfoForm_content"]')
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: описание клиники / gde.ru")
        pass
    
    # 12. Цена, стоимость
    try:
        if passw and passw.strip() and passw.strip().isdigit():
            zz = brow.find_element(By.XPATH, '//*[@id="AInfoForm_price"]')
            zz.clear()
            zz.send_keys(passw)
    except Exception:
        print("Ошибка: цена / gde.ru")
        pass
    
    # 13. Лицензия
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="AInfoForm_properties_values_116"]')
        zz.clear()
        zz.send_keys("ЛО-041-01050-61/00347983")
    except Exception:
        print("Ошибка: лицензия / gde.ru")
        pass
    
    # 14. Адрес (улица и дом)
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="AInfoForm_address"]')
        zz.clear()
        full_address = f"{street}, {home}"
        zz.send_keys(full_address)
    except Exception:
        print("Ошибка: адрес / gde.ru")
        pass
    
    # 15. Сайт
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="ExternalUrl"]')
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: сайт / gde.ru")
        pass
    
    # 16. Второй чекбокс
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="post_form"]/fieldset/div[9]/div[14]/div/div')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: второй чекбокс / gde.ru")
        pass
    
    sleep(2)
    print("Готово")