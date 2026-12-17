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
        if "narkologicheskie-kliniki" in q or "8" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://narkologicheskie-kliniki.com/dobavit-uchrezhdenie"
    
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
    
    # 1. Название клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_nazvanie_uchrezhdenija_elem"]')
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: название клиники / narkologicheskie-kliniki.com")
        pass
    
    # 2. Телефон клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_telefon_organizacii_elem"]')
        zz.clear()
        zz.send_keys(numpl)
    except Exception:
        print("Ошибка: телефон клиники / narkologicheskie-kliniki.com")
        pass
    
    # 3. Адрес клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_adres_elem"]')
        zz.clear()
        zz.send_keys(ciadress)
    except Exception:
        print("Ошибка: адрес клиники / narkologicheskie-kliniki.com")
        pass
    
    # 4. Сайт клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_oficialnyjj_sajjt_elem"]')
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: сайт клиники / narkologicheskie-kliniki.com")
        pass
    
    # 5. Год основания клиники
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_god_osnovanija_elem"]')
        zz.clear()
        zz.send_keys("2023")
    except Exception:
        print("Ошибка: год основания / narkologicheskie-kliniki.com")
        pass
    
    # 6. График работы
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_grafik_raboty_elem"]')
        zz.clear()
        zz.send_keys(timework)
    except Exception:
        print("Ошибка: график работы / narkologicheskie-kliniki.com")
        pass
    
    # 7. Чекбокс программы лечения 1
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_programma_lechenija"]/div[2]/div/label[1]/input')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: чекбокс программы 1 / narkologicheskie-kliniki.com")
        pass
    
    # 8. Чекбокс программы лечения 4
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_programma_lechenija"]/div[2]/div/label[4]/input')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: чекбокс программы 4 / narkologicheskie-kliniki.com")
        pass
    
    # 9. Стоимость услуги
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_stoimost_rubsutki_elem"]')
        zz.clear()
        zz.send_keys("100")
    except Exception:
        print("Ошибка: стоимость услуги / narkologicheskie-kliniki.com")
        pass
    
    # 10. Краткое описание
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_kratkoe_opisanie_elem"]')
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: краткое описание / narkologicheskie-kliniki.com")
        pass
    
    # 11. Имя пользователя
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_vashe_imja_elem"]')
        zz.clear()
        zz.send_keys(fio)
    except Exception:
        print("Ошибка: имя пользователя / narkologicheskie-kliniki.com")
        pass
    
    # 12. Email пользователя
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_vash_e-mail_elem"]')
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email пользователя / narkologicheskie-kliniki.com")
        pass
    
    # 13. Чекбокс "Являетесь ли вы официальным представителем"
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_javljaetes_li_vy_oficialnym_predstavitelem_organizacii"]/div[2]/div/label[2]/input')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: чекбокс представителя / narkologicheskie-kliniki.com")
        pass
    
    # 14. Последний чекбокс
    try:
        zz = brow.find_element(By.XPATH, '//*[@id="simpleForm2_142_7b4d88bd7d9245140764d1e329b6e3f8"]/div/div/label/input')
        if not zz.is_selected():
            zz.click()
    except Exception:
        print("Ошибка: последний чекбокс / narkologicheskie-kliniki.com")
        pass
    
    sleep(2)
    print("Готово")