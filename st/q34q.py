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
    ct18(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct18(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "yell" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://www.yell.ru/moscow/"
    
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
    
    # 1. Кнопка "Вход"
    try:
        login_btn = brow.find_element(By.XPATH, "//*[@id='header']/div/div/div/span[1]")
        login_btn.click()
        print("Нажата кнопка 'Вход'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Вход' / yell.ru: {e}")
        pass
    
    # 2. Поле для email (фиксированный)
    try:
        email_input = brow.find_element(By.XPATH, "/html/body/div[7]/div[2]/div[2]/div/div/div[2]/div/form/div[1]/div[1]/div/div/div/input")
        email_input.clear()
        email_input.send_keys("crokodilov.genad@yandex.ru")
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / yell.ru: {e}")
        pass
    
    # 3. Поле для пароля (фиксированный)
    try:
        pass_input = brow.find_element(By.XPATH, "/html/body/div[7]/div[2]/div[2]/div/div/div[2]/div/form/div[1]/div[2]/div/div/div/input")
        pass_input.clear()
        pass_input.send_keys("EpaBBR0Hdl")
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / yell.ru: {e}")
        pass
    
    # 4. Кнопка "Войти"
    try:
        submit_btn = brow.find_element(By.XPATH, "/html/body/div[7]/div[2]/div[2]/div/div/div[2]/div/form/div[2]/button/span[1]")
        submit_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(3)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' / yell.ru: {e}")
        pass
    
    # 5. Кнопка "Добавить компанию"
    try:
        add_company_btn = brow.find_element(By.XPATH, "/html/body/div[2]/div/div[1]/div[1]/ul/li[2]/a/span")
        add_company_btn.click()
        print("Нажата кнопка 'Добавить компанию'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить компанию' / yell.ru: {e}")
        pass
    
    # 6. Выбор города
    try:
        city_btn = brow.find_element(By.XPATH, "/html/body/div[1]/div/div[1]/div[4]/div/span")
        city_btn.click()
        print("Открыт список городов")
        sleep(2)
        
        # Ищем нужный город в списке
        city_found = False
        city_items = brow.find_elements(By.XPATH, "//div[@id='citylist']//a[contains(@class, 'button-filter__list-item-text')]")
        for item in city_items:
            item_text = item.text.strip()
            if city and city.lower() in item_text.lower():
                item.click()
                city_found = True
                print(f"Выбран город: {item_text}")
                sleep(2)
                break
        
        if not city_found:
            print(f"Город '{city}' не найден, оставляем текущий")
    except Exception as e:
        print(f"Ошибка выбора города / yell.ru: {e}")
        pass
    
    # 7. Название компании
    try:
        elem = brow.find_element(By.XPATH, "/html/body/form/div/div[2]/div/div[1]/div/div/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Название компании заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название компании / yell.ru: {e}")
        pass
    
    # 8. Выбор категории
    try:
        category_btn = brow.find_element(By.XPATH, "/html/body/form/div/div[3]/div[1]/div[1]/div/div/div/div/label[1]")
        category_btn.click()
        print("Открыт список категорий")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор категории / yell.ru: {e}")
        pass
    
    # 9. Выбор категории "Медицина" (label[12])
    try:
        medicine_category = brow.find_element(By.XPATH, "/html/body/form/div/div[3]/div[1]/div[1]/div/div/div/div/label[12]/span")
        medicine_category.click()
        print("Выбрана категория: Медицина")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор категории 'Медицина' / yell.ru: {e}")
        pass
    
    # 10. Подкатегория
    try:
        subcategory_btn = brow.find_element(By.XPATH, "/html/body/form/div/div[3]/div[1]/div[2]/div/div/div")
        subcategory_btn.click()
        sleep(1)
    except Exception as e:
        print(f"Ошибка: открытие подкатегории / yell.ru: {e}")
        pass
    
    # 11. Выбор подкатегории "Больницы и поликлиники" (label[4])
    try:
        subcategory_item = brow.find_element(By.XPATH, "/html/body/form/div/div[3]/div[1]/div[2]/div/div/div/div/label[4]/span")
        subcategory_item.click()
        print("Выбрана подкатегория: Больницы и поликлиники")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор подкатегории / yell.ru: {e}")
        pass
    
    # 12. Адрес
    try:
        address_input = brow.find_element(By.XPATH, "/html/body/form/div/div[5]/div[1]/div[1]/div/div[1]/tags-input/div/div/input")
        address_input.clear()
        address_input.send_keys(f"{city}, {street}, {home}")
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / yell.ru: {e}")
        pass
    
    # 13. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        phone_input = brow.find_element(By.XPATH, "/html/body/form/div/div[6]/div/div[1]/div[1]/div/div/div/input")
        phone_input.clear()
        phone_input.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / yell.ru: {e}")
        pass
    
    # 14. Email
    try:
        email_input = brow.find_element(By.XPATH, "/html/body/form/div/div[6]/div/div[2]/div[1]/div/div/div/input")
        email_input.clear()
        email_input.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / yell.ru: {e}")
        pass
    
    # 15. URL сайта
    try:
        url_input = brow.find_element(By.XPATH, "/html/body/form/div/div[6]/div/div[3]/div/div/div/div/input")
        url_input.clear()
        url_input.send_keys(url)
        print("URL сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле URL сайта / yell.ru: {e}")
        pass
    
    # 16. Тумблер
    try:
        toggle = brow.find_element(By.XPATH, "/html/body/form/div/div[7]/div/div/div/div/div/label/div[2]")
        toggle.click()
        print("Тумблер переключен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: тумблер / yell.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / yell.ru")
    return 1