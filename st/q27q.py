import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct2(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct2(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "rusmed" in q or "27" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "http://www.rusmed.ru/comp_reg/clinic"
    
    # Увеличиваем таймаут загрузки страницы до 60 секунд
    brow.set_page_load_timeout(60)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (60 сек). Пробуем обновить...")
        try:
            brow.refresh()
            sleep(5)
        except:
            print("❌ Не удалось загрузить страницу, пропускаем...")
            return 0
    
    sleep(3)
    
    # Ожидание решения капчи (если появится)
    try:
        WebDriverWait(brow, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
        )
        print("⚠️ Капча! Жду решения...")
        WebDriverWait(brow, 300).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, "iframe[title*='reCAPTCHA']"))
        )
        print("✅ Капча решена!")
        brow.refresh()
        sleep(3)
    except TimeoutException:
        print("Капча не обнаружена или таймаут, продолжаем...")
    except Exception:
        pass
    
    # Вспомогательные функции
    def inp(xpath, param):
        try:
            elem = brow.find_element(By.XPATH, xpath)
            elem.clear()
            elem.send_keys(param)
        except Exception:
            print(f"Ошибка ввода: {xpath}")
            pass
    
    def click(xpath):
        try:
            brow.find_element(By.XPATH, xpath).click()
        except Exception:
            print(f"Ошибка клика: {xpath}")
            pass
    
    def sel(xpath, option_xpath):
        try:
            select_elem = brow.find_element(By.XPATH, xpath)
            option = select_elem.find_element(By.XPATH, option_xpath)
            option.click()
        except Exception:
            print(f"Ошибка выбора из списка: {xpath}")
            pass
    
    # 1. ФИО того кто регает карточку
    inp("//*[@id='content']/form/table[2]/tbody/tr[9]/td[2]/input", fio)
    
    # 2. Должность
    position = namepers if namepers and namepers.strip() else "администратор"
    inp("//*[@id='content']/form/table[2]/tbody/tr[12]/td[2]/input", position)
    
    # 3. Email
    inp("//*[@id='comp_user_mail']", mail)
    
    # 4. Логин (вставляем email)
    inp("//*[@id='comp_user_login']", mail)
    
    # 5. Пароль
    inp("//*[@id='comp_user_pass']", passw)
    
    # 6. Повторить пароль
    inp("//*[@id='comp_user_pass2']", passw)
    
    # 7. Название клиники
    inp("//*[@id='content']/form/table[2]/tbody/tr[25]/td[2]/input", namecl)
    
    # 8. Выбор из выпадающего списка (option[2])
    sel("//*[@id='content']/form/table[2]/tbody/tr[28]/td[2]/select", "./option[2]")
    
    # 9. ФИО руководителя
    inp("//*[@id='content']/form/table[2]/tbody/tr[30]/td[2]/input", "Черкасов Сергей Иванович")
    
    # 10. Выбор страны (option[2])
    sel("//*[@id='id_country']", "./option[2]")
    
    # 11. Адрес (город, улица, дом)
    full_address = f"{city}, {street}, {home}"
    inp("//*[@id='content']/form/table[2]/tbody/tr[34]/td[2]/textarea", full_address)
    
    # 12. Телефон
    inp("//*[@id='content']/form/table[2]/tbody/tr[34]/td[2]/input[1]", numclinic)
    
    # 13. Описание клиники
    inp("//*[@id='content']/form/table[2]/tbody/tr[36]/td[2]/textarea", desc)
    
    # 14. Ключевые слова
    if keysl:
        inp("//*[@id='content']/form/table[2]/tbody/tr[39]/td[2]/textarea", keysl)
    
    # 15. Ссылка на сайт
    inp("//*[@id='content']/form/table[2]/tbody/tr[42]/td[2]/input", url)
    
    # 16. Чекбоксы
    click("//*[@id='chk416']")
    click("//*[@id='chk425']")
    
    sleep(2)
    print("Готово")
    return 1