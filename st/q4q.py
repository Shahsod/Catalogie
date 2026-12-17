import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct1(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "prostoboss" in q or "4" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://prostoboss.com/company/add"
    
    brow.get(url=w)
    sleep(3)
    
    # 1. Название клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="addcompanyform-company_name"]')
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: название клиники / prostoboss.com")
        pass
    
     # 2. Адрес клиники (город, улица, дом)
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="company-place"]')
        zz.clear()
        # Формируем адрес: город, улица, дом
        full_address = f"{city}, {street}, {home}"
        zz.send_keys(full_address)
    except Exception:
        print("Ошибка: адрес клиники / prostoboss.com")
        pass
    
    # 3. Выпадающий список сферы деятельности (фиксированный: optgroup[4]/option[27])
    try:
        # Кликаем на select, чтобы открыть список
        brow.find_element(By.XPATH, '//*[@id="addcompanyform-company_sphere_id"]').click()
        sleep(1)
        # Выбираем конкретный option
        zz = brow.find_element(By.XPATH, '//*[@id="addcompanyform-company_sphere_id"]/optgroup[4]/option[27]')
        zz.click()
    except Exception:
        print("Ошибка: выбор сферы деятельности / prostoboss.com")
        pass
    
    # 4. Сайт
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="addcompanyform-company_site"]')
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: сайт / prostoboss.com")
        pass
    
    # 5. Номер телефона
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="addcompanyform-company_phone"]')
        zz.clear()
        zz.send_keys(numpl)  # Формат +7XXXXXXXXXX
    except Exception:
        print("Ошибка: номер телефона / prostoboss.com")
        pass
    
    # 6. Описание клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="addcompanyform-company_description"]')
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: описание клиники / prostoboss.com")
        pass
    
    # 7. Email пользователя
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="addcompanyform-registration_email"]')
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email пользователя / prostoboss.com")
        pass
    
    # 8. Имя пользователя
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="addcompanyform-registration_username"]')
        zz.clear()
        # Используем логин (login) или часть email
        zz.send_keys(login)
    except Exception:
        print("Ошибка: имя пользователя / prostoboss.com")
        pass
    
    sleep(2)
    print(f"Заполнено 8 полей на prostoboss.com")


# import array as arr
# from time import sleep
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# import os

# def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
#     br = brow
#     brow.execute_script("window.open('');")
#     brow.switch_to.window(brow.window_handles[z])
#     ct1(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

# def ct1(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
#     wwww = notwww.split("\n")
#     for q in wwww:
#         if "spravochniki" in q or "28" in q:  # ← Номер 28 (заменяем placesrf)
#             w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
#             return 0
#         else:
#             w = "https://spravochniki.top/add"
    
#     brow.get(url=w)
#     sleep(3)
    
#     # 1. Название клиники
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-name"]')
#         zz.clear()
#         zz.send_keys(namecl)
#     except Exception:
#         print("Ошибка: название клиники / spravochniki.top")
#         pass
    
#     # 2. Подзаголовок (оставляем пустым или используем tupecl)
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-subtitle"]')
#         zz.clear()
#         zz.send_keys(tupecl)
#     except Exception:
#         print("Ошибка: подзаголовок / spravochniki.top")
#         pass
    
#     # 3. Описание
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-description"]')
#         zz.clear()
#         zz.send_keys(desc)
#     except Exception:
#         print("Ошибка: описание / spravochniki.top")
#         pass
    
#     # 4. Выпадающий список 1 (фиксированный option[9])
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="groups1"]/option[9]')
#         zz.click()
#     except Exception:
#         print("Ошибка: список 1 / spravochniki.top")
#         pass
    
#     # 5. Выпадающий список 2 (фиксированный option[1])
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="groups2"]/option[1]')
#         zz.click()
#     except Exception:
#         print("Ошибка: список 2 / spravochniki.top")
#         pass
    
#     # 6. Выпадающий список 3 (фиксированный option[2])
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="groups3"]/option[2]')
#         zz.click()
#     except Exception:
#         print("Ошибка: список 3 / spravochniki.top")
#         pass
    
#     # 7. Ключевые слова
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-relations"]')
#         zz.clear()
#         zz.send_keys(keysl)
#     except Exception:
#         print("Ошибка: ключевые слова / spravochniki.top")
#         pass
    
#     # 8. Область (динамический выбор по cityr)
#     try:
#         # Открываем выпадающий список
#         brow.find_element(By.XPATH, '//*[@id="firmform-region_id"]').click()
#         sleep(0.5)
#         # Ищем option с текстом cityr
#         region_option = brow.find_element(By.XPATH, f'//*[@id="firmform-region_id"]/option[contains(text(), "{cityr}")]')
#         region_option.click()
#     except Exception:
#         print(f"Ошибка: выбор области '{cityr}' / spravochniki.top")
#         pass
    
#     # 9. Город (динамический выбор по city)
#     try:
#         sleep(1)  # Ждём обновления списка городов
#         brow.find_element(By.XPATH, '//*[@id="firmform-city_id"]').click()
#         sleep(0.5)
#         # Ищем option с текстом city
#         city_option = brow.find_element(By.XPATH, f'//*[@id="firmform-city_id"]/option[contains(text(), "{city}")]')
#         city_option.click()
#     except Exception:
#         print(f"Ошибка: выбор города '{city}' / spravochniki.top")
#         pass
    
#     # 10. Индекс
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-postal"]')
#         zz.clear()
#         zz.send_keys(ind)
#     except Exception:
#         print("Ошибка: индекс / spravochniki.top")
#         pass
    
#     # 11. Улица
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-street"]')
#         zz.clear()
#         zz.send_keys(street)
#     except Exception:
#         print("Ошибка: улица / spravochniki.top")
#         pass
    
#     # 12. Дом
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-home"]')
#         zz.clear()
#         zz.send_keys(home)
#     except Exception:
#         print("Ошибка: дом / spravochniki.top")
#         pass
    
#     # 13. Телефон
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-phones-0"]')
#         zz.clear()
#         zz.send_keys(numpl)
#     except Exception:
#         print("Ошибка: телефон / spravochniki.top")
#         pass
    
#     # 14. Email клиники
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-emails-0"]')
#         zz.clear()
#         zz.send_keys(mail)
#     except Exception:
#         print("Ошибка: email клиники / spravochniki.top")
#         pass
    
#     # 15. Сайт
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-sites-0"]')
#         zz.clear()
#         zz.send_keys(url)
#     except Exception:
#         print("Ошибка: сайт / spravochniki.top")
#         pass
    
#     # 16-17. График работы
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-worktime-a_s"]')
#         zz.clear()
#         zz.send_keys("00:00")
#     except Exception:
#         print("Ошибка: время работы С / spravochniki.top")
#         pass
    
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="firmform-worktime-a_e"]')
#         zz.clear()
#         zz.send_keys("00:00")
#     except Exception:
#         print("Ошибка: время работы ДО / spravochniki.top")
#         pass
    
#     # 18. Email регистрирующего
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="user-email"]')
#         zz.clear()
#         zz.send_keys(mail)
#     except Exception:
#         print("Ошибка: email регистрирующего / spravochniki.top")
#         pass
    
#     # 19. Пароль
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="user-pass1"]')
#         zz.clear()
#         zz.send_keys(passw)
#     except Exception:
#         print("Ошибка: пароль / spravochniki.top")
#         pass
    
#     # 20. Повторить пароль
#     try:
#         zz = brow.find_element(By.XPATH, '//*[@id="user-pass2"]')
#         zz.clear()
#         zz.send_keys(passw)
#     except Exception:
#         print("Ошибка: повторить пароль / spravochniki.top")
#         pass
    
#     sleep(2)
#     print(f"Заполнено 20 полей на spravochniki.top (город: {city}, область: {cityr})")