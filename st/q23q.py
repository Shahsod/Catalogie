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
    ct22(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct22(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "doskainfo" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://www.doskainfo.ru/q/show_edit_adv/fa/-1/"
    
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
    
    # 1. Выбор категории "Услуги" (option[16])
    try:
        category1_select = Select(brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[2]/td[2]/select"))
        category1_select.select_by_index(15)
        print("Выбрана категория: Услуги")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор категории / doskainfo.ru: {e}")
        pass
    
    # 2. Выбор подкатегории "Красота, здоровье" (option[7])
    try:
        category2_select = Select(brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[3]/td[2]/select"))
        category2_select.select_by_index(6)
        print("Выбрана подкатегория: Красота, здоровье")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор подкатегории / doskainfo.ru: {e}")
        pass
    
    # 3. Выбор типа объявления (option[3])
    try:
        type_select = Select(brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[5]/td[2]/select"))
        type_select.select_by_index(2)
        print("Выбран тип: Продам, предлагаю")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор типа / doskainfo.ru: {e}")
        pass
    
    # 4. Выбор срока (option[4] - месяц)
    try:
        period_select = Select(brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[6]/td[2]/select"))
        period_select.select_by_index(3)
        print("Выбран срок: месяц")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор срока / doskainfo.ru: {e}")
        pass
    
    # 5. Имя
    try:
        elem = brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[9]/td[2]/input")
        elem.clear()
        elem.send_keys(fio)
        print("Имя заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / doskainfo.ru: {e}")
        pass
    
    # 6. E-mail
    try:
        elem = brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[10]/td[2]/input")
        elem.clear()
        elem.send_keys(mail)
        print("E-mail заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / doskainfo.ru: {e}")
        pass
    
    # 7. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        elem = brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[11]/td[2]/input")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / doskainfo.ru: {e}")
        pass
    
    # 8. Выбор города из выпадающего списка
    try:
        city_select = Select(brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[12]/td[2]/select"))
        
        city_found = False
        for option in city_select.options:
            if city and city.lower() in option.text.lower():
                city_select.select_by_visible_text(option.text)
                city_found = True
                print(f"Выбран город: {option.text}")
                break
        
        if not city_found:
            print(f"Город '{city}' не найден, выбираем Москву")
            for option in city_select.options:
                if "Москва" in option.text:
                    city_select.select_by_visible_text(option.text)
                    print("Выбрана Москва")
                    break
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора города / doskainfo.ru: {e}")
        pass
    
    # 9. URL сайта
    try:
        elem = brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[14]/td[2]/input")
        elem.clear()
        elem.send_keys(url)
        print("URL сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле URL сайта / doskainfo.ru: {e}")
        pass
    
    # 10. Чекбокс
    try:
        checkbox = brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[15]/td/div/input")
        if not checkbox.is_selected():
            checkbox.click()
        print("Чекбокс выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс / doskainfo.ru: {e}")
        pass
    
    # 11. Заголовок (название клиники)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='header_field']/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Заголовок заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле заголовок / doskainfo.ru: {e}")
        pass
    
    # 12. Описание
    try:
        elem = brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[18]/td[2]/textarea")
        elem.clear()
        elem.send_keys(desc)
        print("Описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / doskainfo.ru: {e}")
        pass
    
    # 13. Цена (99)
    try:
        elem = brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[19]/td[2]/input")
        elem.clear()
        elem.send_keys("99")
        print("Цена заполнена: 99")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле цена / doskainfo.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / doskainfo.ru")
    return 1