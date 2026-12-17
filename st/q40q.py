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
    ct13(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct13(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "tradedir" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://cabinet.tradedir.ru/users/goods/"
    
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
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/table/tbody/tr[1]/td[2]/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Название компании заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название компании / tradedir.ru: {e}")
        pass
    
    # 2. ФИО
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/table/tbody/tr[2]/td[2]/input[1]")
        elem.clear()
        elem.send_keys(fio)
        print("ФИО заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ФИО / tradedir.ru: {e}")
        pass
    
    # 3. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/table/tbody/tr[3]/td[2]/input[1]")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / tradedir.ru: {e}")
        pass
    
    # 4. Пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/table/tbody/tr[4]/td[2]/input")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / tradedir.ru: {e}")
        pass
    
    # 5. Повторить пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/table/tbody/tr[5]/td[2]/input")
        elem.clear()
        elem.send_keys(passw)
        print("Повтор пароля заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле повторить пароль / tradedir.ru: {e}")
        pass
    
    # 6. Кнопка Регистрация
    try:
        reg_btn = brow.find_element(By.XPATH, "//*[@id='form_reg']/table/tbody/tr[7]/td[2]/input[2]")
        reg_btn.click()
        print("Нажата кнопка 'Регистрация'")
        sleep(3)
    except Exception as e:
        print(f"Ошибка: кнопка 'Регистрация' / tradedir.ru: {e}")
        pass
    
    # 7. Описание деятельности
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='center_col']/div[2]/div[2]/form/table[1]/tbody/tr[3]/td[2]/textarea")
        elem.clear()
        elem.send_keys(desc)
        print("Описание деятельности заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание деятельности / tradedir.ru: {e}")
        pass
    
    # 8. Регион (выпадающий список)
    try:
        region_select = Select(brow.find_element(By.XPATH, "//*[@id='_region_id']"))
        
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
        print(f"Ошибка выбора региона / tradedir.ru: {e}")
        pass
    
    # 9. Город (выпадающий список)
    try:
        city_select = Select(brow.find_element(By.XPATH, "//*[@id='_city_id']"))
        
        city_found = False
        for option in city_select.options:
            if city and city.lower() in option.text.lower():
                city_select.select_by_visible_text(option.text)
                city_found = True
                print(f"Выбран город: {option.text}")
                break
        
        if not city_found:
            print(f"Город '{city}' не найден")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора города / tradedir.ru: {e}")
        pass
    
    # 10. Индекс
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='center_col']/div[2]/div[2]/form/table[2]/tbody/tr[4]/td[2]/input")
        elem.clear()
        elem.send_keys(ind)
        print("Индекс заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле индекс / tradedir.ru: {e}")
        pass
    
    # 11. Улица
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='_street']")
        elem.clear()
        elem.send_keys(street)
        print("Улица заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле улица / tradedir.ru: {e}")
        pass
    
    # 12. Дом
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='_house']")
        elem.clear()
        elem.send_keys(home)
        print("Дом заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле дом / tradedir.ru: {e}")
        pass
    
    # 13. Телефон (разбиваем на 3 части)
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        # Разбиваем на части
        if len(clean_phone) >= 10:
            part1 = clean_phone[0:3]
            part2 = clean_phone[3:6]
            part3 = clean_phone[6:]
        else:
            part1 = clean_phone[0:2] if len(clean_phone) > 2 else clean_phone
            part2 = clean_phone[2:5] if len(clean_phone) > 5 else clean_phone[2:]
            part3 = clean_phone[5:] if len(clean_phone) > 5 else ""
        
        elem1 = brow.find_element(By.XPATH, "//*[@id='_ph_1']")
        elem1.clear()
        elem1.send_keys(part1)
        
        elem2 = brow.find_element(By.XPATH, "//*[@id='_ph_2']")
        elem2.clear()
        elem2.send_keys(part2)
        
        elem3 = brow.find_element(By.XPATH, "//*[@id='_ph_3']")
        elem3.clear()
        elem3.send_keys(part3)
        
        print(f"Телефон заполнен: {part1}-{part2}-{part3}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефона / tradedir.ru: {e}")
        pass
    
    # 14. Сайт компании
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='center_col']/div[2]/div[2]/form/table[2]/tbody/tr[11]/td[2]/input")
        elem.clear()
        elem.send_keys(url)
        print("Сайт компании заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле сайт компании / tradedir.ru: {e}")
        pass
    
    # 15. Рубрика (option[11])
    try:
        category_option = brow.find_element(By.XPATH, "//*[@id='_category_id']/option[11]")
        category_option.click()
        print("Выбрана рубрика")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора рубрики / tradedir.ru: {e}")
        pass
    
    # 16. Подрубрика (option[13])
    try:
        subcategory_option = brow.find_element(By.XPATH, "//*[@id='_pid']/option[13]")
        subcategory_option.click()
        print("Выбрана подрубрика")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора подрубрики / tradedir.ru: {e}")
        pass
    
    # 17. Кнопка Сохранить
    try:
        save_btn = brow.find_element(By.XPATH, "//*[@id='center_col']/div[2]/div[2]/form/table[3]/tbody/tr[3]/td/p/input[1]")
        save_btn.click()
        print("Нажата кнопка 'Сохранить'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Сохранить' / tradedir.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / tradedir.ru")
    return 1