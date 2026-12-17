import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import os
import re

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct9(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct9(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "povezlo" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://povezlo.su/dobavit-sait"
    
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
    
    # 1. Ссылка на сайт
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='formAddUrl']/table/tbody/tr[1]/td[4]/input")
        elem.clear()
        elem.send_keys(url)
        print("Ссылка на сайт заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ссылка на сайт / povezlo.su: {e}")
        pass
    
    # 2. Выбор категории "Наркологические клиники"
    try:
        # Находим выпадающий список и выбираем option[225] (Наркологические клиники)
        category_select = Select(brow.find_element(By.XPATH, "//*[@id='formAddUrl']/table/tbody/tr[4]/td[2]/select"))
        category_select.select_by_value("225")
        print("Выбрана категория: Наркологические клиники")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора категории / povezlo.su: {e}")
        # Альтернативный способ через XPath
        try:
            category_option = brow.find_element(By.XPATH, "//*[@id='formAddUrl']/table/tbody/tr[4]/td[2]/select/optgroup[8]/option[10]")
            category_option.click()
            print("Выбрана категория: Наркологические клиники (альтернативный способ)")
            sleep(1)
        except Exception as e2:
            print(f"Ошибка выбора категории (альтернативный) / povezlo.su: {e2}")
            pass
    
    # 3. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='formAddUrl']/table/tbody/tr[6]/td[2]/input")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / povezlo.su: {e}")
        pass
    
    sleep(2)
    print("Готово / povezlo.su")
    return 1