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
    ct7(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct7(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "нарколог" in q or "xn--80aalwqglfe" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://xn--80aalwqglfe.xn--b1ajukhp0cb.xn--p1ai/add/firm"
    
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
    
    # 1. Логин (используем email)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[1]/div[2]/div/input")
        elem.clear()
        elem.send_keys(mail)
        print("Логин заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле логин / нарколог.рф: {e}")
        pass
    
    # 2. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[1]/div[3]/div[1]/input")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / нарколог.рф: {e}")
        pass
    
    # 3. Название клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[2]/div[3]/div/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Название клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название клиники / нарколог.рф: {e}")
        pass
    
    # 4. Подзаголовок клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[2]/div[4]/div[1]/input")
        elem.clear()
        elem.send_keys(unamecl)
        print("Подзаголовок клиники заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле подзаголовок / нарколог.рф: {e}")
        pass
    
    # 5. Описание клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[2]/div[5]/textarea")
        elem.clear()
        elem.send_keys(desc)
        print("Описание клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / нарколог.рф: {e}")
        pass
    
    # 6. Выбор из первого выпадающего списка (option[11])
    try:
        select1 = Select(brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[2]/div[6]/div[1]/select[1]"))
        select1.select_by_index(10)  # option[11]
        print("Выбран первый пункт из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: первый выпадающий список / нарколог.рф: {e}")
        pass
    
    # 7. Выбор из второго выпадающего списка (option[21])
    try:
        select2 = Select(brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[2]/div[6]/div[1]/select[2]"))
        select2.select_by_index(20)  # option[21]
        print("Выбран второй пункт из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: второй выпадающий список / нарколог.рф: {e}")
        pass
    
    # 8. Кнопка "Добавить"
    try:
        add_btn = brow.find_element(By.XPATH, "//*[@id='add-group']")
        add_btn.click()
        print("Нажата кнопка 'Добавить'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить' / нарколог.рф: {e}")
        pass
    
    # 9. Индекс
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[3]/div[3]/div/input")
        elem.clear()
        elem.send_keys(ind)
        print("Индекс заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле индекс / нарколог.рф: {e}")
        pass
    
    # 10. Выбор области/региона
    try:
        region_select = Select(brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[3]/div[4]/div[1]/select[1]"))
        
        found = False
        for option in region_select.options:
            if cityr and cityr.strip() in option.text:
                region_select.select_by_visible_text(option.text)
                found = True
                print(f"Выбрана область: {option.text}")
                break
        
        if not found:
            print(f"Область '{cityr}' не найдена")
        sleep(2)
    except Exception as e:
        print(f"Ошибка выбора области / нарколог.рф: {e}")
        pass
    
    # 11. Выбор города
    try:
        city_select = Select(brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[3]/div[4]/div[1]/select[2]"))
        
        found_city = False
        for option in city_select.options:
            if city and city.strip() in option.text:
                city_select.select_by_visible_text(option.text)
                found_city = True
                print(f"Выбран город: {option.text}")
                break
        
        if not found_city:
            print(f"Город '{city}' не найден")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора города / нарколог.рф: {e}")
        pass
    
    # 12. Улица
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[3]/div[5]/div/input")
        elem.clear()
        elem.send_keys(street)
        print("Улица заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле улица / нарколог.рф: {e}")
        pass
    
    # 13. Дом
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[3]/div[6]/div/input")
        elem.clear()
        elem.send_keys(home)
        print("Дом заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле дом / нарколог.рф: {e}")
        pass
    
    # 14. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[4]/div[3]/div/input")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / нарколог.рф: {e}")
        pass
    
    # 15. Email сайта
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[4]/div[5]/div/input")
        elem.clear()
        elem.send_keys(mail)
        print("Email сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email сайта / нарколог.рф: {e}")
        pass
    
    # 16. Ссылка на сайт
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='firm-form']/fieldset[4]/div[6]/div/input")
        elem.clear()
        elem.send_keys(url)
        print("Ссылка на сайт заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ссылка на сайт / нарколог.рф: {e}")
        pass
    
    # 17. График работы (все поля с name="worktime[*][]")
    try:
        time_inputs = brow.find_elements(By.XPATH, "//input[contains(@name, 'worktime')]")
        for time_input in time_inputs:
            brow.execute_script("arguments[0].scrollIntoView(true);", time_input)
            sleep(0.3)
            time_input.clear()
            time_input.send_keys("00:00 - 23:55")
        print("График работы заполнен (все дни: 00:00 - 23:55)")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поля графика работы / нарколог.рф: {e}")
        pass
    
    # 18. Чекбокс
    try:
        checkbox = brow.find_element(By.XPATH, "//*[@id='persinfo']")
        if not checkbox.is_selected():
            checkbox.click()
        print("Чекбокс выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс / нарколог.рф: {e}")
        pass
    
    sleep(2)
    print("Готово / нарколог.рф")
    return 1