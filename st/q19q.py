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
        if "rydo" in q or "19" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://rydo.ru/podat-obyavlenie/"
    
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
    
    # 1. Выбор города (открывает меню с областями и городами)
    try:
        brow.find_element(By.XPATH, '//*[@id="select-location"]').click()
        sleep(2)
        
        # Сначала ищем область (cityr) в открывшемся меню
        region_xpath = f"//a[contains(text(), '{cityr}')]"
        brow.find_element(By.XPATH, region_xpath).click()
        sleep(1)
        
        # Затем ищем город (city)
        city_xpath = f"//a[contains(text(), '{city}')]"
        brow.find_element(By.XPATH, city_xpath).click()
        sleep(2)
    except Exception:
        print(f"Ошибка: выбор города '{city}' (область '{cityr}') / rydo.ru")
        pass
    
    # 2. Категория "Услуги" (первый уровень)
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[2]/div[2]/div/ul[2]/li[4]/a')
        zz.click()
        sleep(1)
    except Exception:
        print("Ошибка: категория 'Услуги' / rydo.ru")
        pass
    
    # 3. Конкретная подкатегория (второй уровень)
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[2]/div[2]/div/ul[2]/li[21]/a')
        zz.click()
        sleep(1)
    except Exception:
        print("Ошибка: подкатегория / rydo.ru")
        pass
    
    # 4. Заголовок, название клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[3]/div[2]/input')
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: заголовок / rydo.ru")
        pass
    
    # 5. Описание клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[4]/div[2]/textarea')
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: описание / rydo.ru")
        pass
    
    # 6. Цена
    try:
        if passw and passw.strip() and passw.strip().isdigit():
            zz = brow.find_element(By.XPATH, '//*[@id="add-bl-price"]/div[2]/input')
            zz.clear()
            zz.send_keys(passw)
    except Exception:
        print("Ошибка: цена / rydo.ru")
        pass
    
    # 7. Телефон
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[7]/div[2]/input')
        zz.clear()
        zz.send_keys(numpl)
    except Exception:
        print("Ошибка: телефон / rydo.ru")
        pass
    
    # 8. Email клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[8]/div[2]/input')
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email клиники / rydo.ru")
        pass
    
    # 9. Чекбокс 1
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[9]/div[2]/div[1]/label/input')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: чекбокс 1 / rydo.ru")
        pass
    
    # 10. Чекбокс 2
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="sd4jfgh7gkhs45fds5jh"]/div[9]/div[2]/div[2]/label/input')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: чекбокс 2 / rydo.ru")
        pass
    
    sleep(2)
    print("Готово")