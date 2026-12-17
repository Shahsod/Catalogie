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
        if "medfirms" in q or "28" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "http://medfirms.ru/board/?tdd"
    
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
    
    # 1. Первый выпадающий список (option[17])
    try:
        brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[1]/td[2]/select').click()
        sleep(0.5)
        brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[1]/td[2]/select/option[17]').click()
    except Exception:
        print("Ошибка: первый выпадающий список / medfirms.ru")
        pass
    
    # 2. Второй выпадающий список (option[3])
    try:
        brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[2]/td[2]/select').click()
        sleep(0.5)
        brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[2]/td[2]/select/option[3]').click()
    except Exception:
        print("Ошибка: второй выпадающий список / medfirms.ru")
        pass
    
    # 3. Тема объявления (название клиники)
    try:
        zz = brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[3]/td[2]/input')
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: тема объявления / medfirms.ru")
        pass
    
    # 4. Описание клиники
    try:
        zz = brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[4]/td[2]/textarea')
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: описание клиники / medfirms.ru")
        pass
    
    # 5. Имя пользователя
    try:
        zz = brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[7]/td[2]/input')
        zz.clear()
        zz.send_keys(fio)
    except Exception:
        print("Ошибка: имя пользователя / medfirms.ru")
        pass
    
    # 6. Город
    try:
        zz = brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[8]/td[2]/input')
        zz.clear()
        zz.send_keys(city)
    except Exception:
        print("Ошибка: город / medfirms.ru")
        pass
    
    # 7. Телефон
    try:
        zz = brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[9]/td[2]/input')
        zz.clear()
        zz.send_keys(numpl)
    except Exception:
        print("Ошибка: телефон / medfirms.ru")
        pass
    
    # 8. Email
    try:
        zz = brow.find_element(By.XPATH, '/html/body/table[2]/tbody/tr/td[1]/table/tbody/tr[10]/td[2]/input')
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email / medfirms.ru")
        pass
    
    sleep(2)
    print("Готово")