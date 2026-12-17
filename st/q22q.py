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
        if "med-firmika" in q or "22" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://med-firmika.ru/p_firm_add"
    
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
    
    # 1. Выпадающий список города (фиксированный option[3])
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="form_find_firm"]/fieldset/div/div[1]/div[1]/select/option[3]')
        zz.click()
    except Exception:
        print("Ошибка: выбор города / med-firmika.ru")
        pass
    
    # 2. Адрес полный с городом
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="form_find_firm"]/fieldset/div/div[2]/div[1]/input')
        zz.clear()
        full_address = f"{city}, {street}, {home}"
        zz.send_keys(full_address)
    except Exception:
        print("Ошибка: адрес полный / med-firmika.ru")
        pass
    
    # 3. Название клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="form_find_firm"]/fieldset/div/div[1]/div[2]/input')
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: название клиники / med-firmika.ru")
        pass
    
    # 4. Телефон
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="form_find_firm"]/fieldset/div/div[2]/div[2]/input')
        zz.clear()
        zz.send_keys(numpl)
    except Exception:
        print("Ошибка: телефон / med-firmika.ru")
        pass
    
    # 5. Сайт
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="form_find_firm"]/fieldset/div/div[1]/div[3]/input')
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: сайт / med-firmika.ru")
        pass
    
    sleep(2)
    print("Готово")