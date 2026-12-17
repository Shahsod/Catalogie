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
    ct3(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct3(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "big-book-med" in q or "0" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://big-book-med.ru"
    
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
    
    # 1. Кнопка "Добавить организацию"
    try:
        add_btn = brow.find_element(By.XPATH, "/html/body/footer/div[1]/div[1]/noindex/div[1]/ul/li[3]/a")
        add_btn.click()
        print("Нажата кнопка 'Добавить организацию'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить организацию' не найдена / big-book-med.ru: {e}")
        pass
    
    # 2. Поле email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='email']")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
    except Exception as e:
        print(f"Ошибка: поле email / big-book-med.ru: {e}")
        pass
    
    # 3. Поле пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='pass']")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
    except Exception as e:
        print(f"Ошибка: поле пароль / big-book-med.ru: {e}")
        pass
    
    # 4. Поле повторить пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='repass']")
        elem.clear()
        elem.send_keys(passw)
        print("Повтор пароля заполнен")
    except Exception as e:
        print(f"Ошибка: поле повторить пароль / big-book-med.ru: {e}")
        pass
    
    # 5. Поле ФИО
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fio']")
        elem.clear()
        elem.send_keys(fio)
        print("ФИО заполнено")
    except Exception as e:
        print(f"Ошибка: поле ФИО / big-book-med.ru: {e}")
        pass
    
    # 6. Поле Должность - всегда "Администратор"
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='post']")
        elem.clear()
        elem.send_keys("Администратор")
        print("Должность заполнена: Администратор")
    except Exception as e:
        print(f"Ошибка: поле Должность / big-book-med.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / big-book-med.ru")
    return 1