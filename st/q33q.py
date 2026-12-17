import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os
import re

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct6(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct6(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "regtorg" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://regtorg.ru/comps/medicinskie-uslugi-zdorove-i-krasota/"
    
    brow.get(url=w)
    sleep(3)
    
    # 1. Кнопка "Добавить компанию"
    try:
        add_btn = brow.find_element(By.XPATH, "//*[@id='addOffer']/a")
        add_btn.click()
        print("Нажата кнопка 'Добавить компанию'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить компанию' / regtorg.ru: {e}")
        pass
    
    # 2. Название клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/div/div/div/table/tbody/tr[1]/td[2]/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Название клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название клиники / regtorg.ru: {e}")
        pass
    
    # 3. ФИО
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/div/div/div/table/tbody/tr[2]/td[2]/input[1]")
        elem.clear()
        elem.send_keys(fio)
        print("ФИО заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ФИО / regtorg.ru: {e}")
        pass
    
    # 4. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/div/div/div/table/tbody/tr[3]/td[2]/input[1]")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / regtorg.ru: {e}")
        pass
    
    # 5. Пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/div/div/div/table/tbody/tr[4]/td[2]/input")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / regtorg.ru: {e}")
        pass
    
    # 6. Повторить пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='form_reg']/div/div/div/table/tbody/tr[5]/td[2]/input")
        elem.clear()
        elem.send_keys(passw)
        print("Повтор пароля заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле повторить пароль / regtorg.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / regtorg.ru")
    return 1