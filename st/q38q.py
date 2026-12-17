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
    ct17(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct17(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "old-board" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://www.old-board.ru/"
    
    brow.set_page_load_timeout(30)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (30 сек). Продолжаем...")
        brow.execute_script("window.stop();")
        sleep(2)
    
    sleep(3)
    
    # 0. Закрытие всплывающего окна (крестик)
    try:
        close_btn = brow.find_element(By.XPATH, "/html/body/div[2]/div[8]/div/div/div[1]/button/span[1]")
        close_btn.click()
        print("Закрыто всплывающее окно")
        sleep(1)
    except Exception as e:
        print(f"Всплывающее окно не обнаружено / old-board.ru: {e}")
        pass
    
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
    
    # 1. Выбор региона
    try:
        # Кликаем по кнопке выбора региона
        region_btn = brow.find_element(By.XPATH, "//*[@id='wrapper']/div[2]/div/div/div/div[2]/a[1]")
        region_btn.click()
        print("Открыт список регионов")
        sleep(2)
        
        # Ищем нужный регион в списке по cityr
        region_found = False
        region_items = brow.find_elements(By.XPATH, "//ul[@id='regionlist']/li/a")
        for item in region_items:
            item_text = item.text.strip()
            if cityr and cityr.lower() in item_text.lower():
                item.click()
                region_found = True
                print(f"Выбран регион: {item_text}")
                sleep(2)
                break
        
        if not region_found:
            print(f"Регион '{cityr}' не найден, выбираем Москву")
            moscow_item = brow.find_element(By.XPATH, "//ul[@id='regionlist']/li/a[text()='Москва']")
            moscow_item.click()
            print("Выбрана Москва")
            sleep(2)
            
    except Exception as e:
        print(f"Ошибка выбора региона / old-board.ru: {e}")
        pass
    
    # 2. Добавить объявление
    try:
        add_btn = brow.find_element(By.XPATH, "//*[@id='wrapper']/div[1]/nav/div/div[2]/div/ul/li[4]/a")
        add_btn.click()
        print("Нажата кнопка 'Добавить объявление'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить объявление' / old-board.ru: {e}")
        pass
    
    # 3. Ваше имя
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='main_form']/div[1]/div/input")
        elem.clear()
        elem.send_keys(fio)
        print("Имя заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле имя / old-board.ru: {e}")
        pass
    
    # 4. E-mail
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='main_form']/div[2]/div/input")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / old-board.ru: {e}")
        pass
    
    # 5. Пароль
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='password1']")
        elem.clear()
        elem.send_keys(passw)
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / old-board.ru: {e}")
        pass
    
    # 6. Заголовок объявления
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='main_form']/div[4]/div/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Заголовок объявления заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле заголовок / old-board.ru: {e}")
        pass
    
    # 7. Выбор из выпадающего списка (option[4])
    try:
        select1 = Select(brow.find_element(By.XPATH, "//*[@id='main_form']/div[5]/div/select"))
        select1.select_by_index(4)
        print("Выбран первый пункт из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: первый выпадающий список / old-board.ru: {e}")
        pass
    
    # 8. Второй выпадающий список (option[15])
    try:
        select2 = Select(brow.find_element(By.XPATH, "//*[@id='main_form']/div[7]/div/div[1]/div/select"))
        select2.select_by_index(15)
        print("Выбран второй пункт из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: второй выпадающий список / old-board.ru: {e}")
        pass
    
    # 9. Третий выпадающий список (option[4])
    try:
        select3 = Select(brow.find_element(By.XPATH, "//*[@id='main_form']/div[7]/div/div[1]/div/div/select"))
        select3.select_by_index(4)
        print("Выбран третий пункт из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: третий выпадающий список / old-board.ru: {e}")
        pass
    
    # 10. Чекбокс
    try:
        checkbox1 = brow.find_element(By.XPATH, "//*[@id='fields']/div[1]/div/div/label[3]")
        if not checkbox1.is_selected():
            checkbox1.click()
        print("Чекбокс выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс / old-board.ru: {e}")
        pass
    
    # 11. Цена
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fields']/div[2]/div/div/input")
        elem.clear()
        elem.send_keys("1")
        print("Цена заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле цена / old-board.ru: {e}")
        pass
    
    # 12. Адрес
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fields']/div[3]/div/input")
        elem.clear()
        elem.send_keys(f"{city}, {street}, {home}")
        print("Адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес / old-board.ru: {e}")
        pass
    
    # 13. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        elem = brow.find_element(By.XPATH, "//*[@id='fields']/div[4]/div/input")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / old-board.ru: {e}")
        pass
    
    # 14. Адрес сайта
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='fields']/div[5]/div/input")
        elem.clear()
        elem.send_keys(url)
        print("Адрес сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле адрес сайта / old-board.ru: {e}")
        pass
    
    # 15. Ключевые слова
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='tagsinput']")
        elem.clear()
        elem.send_keys(keysl)
        print("Ключевые слова заполнены")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ключевые слова / old-board.ru: {e}")
        pass
    
    # 16. Чекбокс "я не робот"
    try:
        robot_checkbox = brow.find_element(By.XPATH, "//*[@id='main_form']/div[11]/div/div/label/label")
        if not robot_checkbox.is_selected():
            robot_checkbox.click()
        print("Чекбокс 'я не робот' выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс 'я не робот' / old-board.ru: {e}")
        pass
    
    # 17. Чекбокс согласия
    try:
        consent_checkbox = brow.find_element(By.XPATH, "//*[@id='main_form']/div[12]/div/div/label/label")
        if not consent_checkbox.is_selected():
            consent_checkbox.click()
        print("Чекбокс согласия выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс согласия / old-board.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / old-board.ru")
    return 1