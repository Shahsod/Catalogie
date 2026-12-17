import array as arr
from time import sleep
import time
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
    ct20(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def wait_for_captcha_to_disappear(brow, timeout=300):
    """
    Ожидает исчезновения капчи с сайта yp.ru.
    Ищет по нескольким универсальным признакам.
    """
    try:
        captcha_present = False
        
        # 1. Проверяем наличие элемента с KillBot
        try:
            kb_element = brow.find_element(By.XPATH, "//div[contains(@class, 'kb-privacy')]")
            if kb_element:
                captcha_present = True
                print("⚠️ Обнаружена капча KillBot! Ожидаем решения...")
        except:
            pass
        
        # 2. Проверяем наличие preloader
        if not captcha_present:
            try:
                preloader = brow.find_element(By.ID, "kb-preloader")
                if preloader:
                    captcha_present = True
                    print("⚠️ Обнаружена капча KillBot (preloader)! Ожидаем решения...")
            except:
                pass
        
        # 3. Проверяем наличие элемента с текстом "User Verification"
        if not captcha_present:
            try:
                verify_text = brow.find_element(By.XPATH, "//div[contains(text(), 'User Verification') or contains(text(), 'Проверка пользователя')]")
                if verify_text:
                    captcha_present = True
                    print("⚠️ Обнаружена капча KillBot (текст верификации)! Ожидаем решения...")
            except:
                pass
        
        # 4. Проверяем наличие элемента с spinner
        if not captcha_present:
            try:
                spinner = brow.find_element(By.CLASS_NAME, "kb-spinner")
                if spinner:
                    captcha_present = True
                    print("⚠️ Обнаружена капча KillBot (spinner)! Ожидаем решения...")
            except:
                pass
        
        # 5. Проверяем наличие элемента с классом, содержащим "kb"
        if not captcha_present:
            try:
                kb_elements = brow.find_elements(By.XPATH, "//div[contains(@class, 'kb-')]")
                if kb_elements and len(kb_elements) > 5:
                    captcha_present = True
                    print("⚠️ Обнаружена капча KillBot (kb-классы)! Ожидаем решения...")
            except:
                pass
        
        if captcha_present:
            print("⏳ Пожалуйста, решите капчу вручную (максимум 300 секунд)...")
            
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    kb_check = brow.find_elements(By.XPATH, "//div[contains(@class, 'kb-privacy')] | //div[@id='kb-preloader'] | //div[contains(text(), 'User Verification')]")
                    if not kb_check:
                        print("✅ Капча решена! Продолжаем...")
                        sleep(2)
                        return True
                except:
                    pass
                sleep(1)
            
            print("⏱️ Таймаут ожидания капчи (300 сек). Продолжаем...")
            return False
        else:
            print("Капча не обнаружена, продолжаем...")
            return True
            
    except Exception as e:
        print(f"Ошибка при проверке капчи: {e}")
        return True

def ct20(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "yp" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://www.yp.ru/user/login/"
    
    brow.set_page_load_timeout(30)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (30 сек). Продолжаем...")
        brow.execute_script("window.stop();")
        sleep(2)
    
    sleep(3)
    
    # ===== ЖДЕМ ИСЧЕЗНОВЕНИЯ КАПЧИ =====
    wait_for_captcha_to_disappear(brow)
    
    # 1. Email
    try:
        email_input = brow.find_element(By.XPATH, "//*[@id='login_form']/label[1]/p/input")
        email_input.clear()
        email_input.send_keys("crokodilov.genad@yandex.ru")
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / yp.ru: {e}")
        pass
    
    # 2. Пароль
    try:
        pass_input = brow.find_element(By.XPATH, "//*[@id='login_form']/label[2]/p/input")
        pass_input.clear()
        pass_input.send_keys("EpaBBR0Hdl")
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / yp.ru: {e}")
        pass
    
    # 3. Кнопка "Войти"
    try:
        login_btn = brow.find_element(By.XPATH, "//*[@id='send_login_data']")
        login_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(3)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' / yp.ru: {e}")
        pass
    
    # ===== СНОВА ЖДЕМ ИСЧЕЗНОВЕНИЯ КАПЧИ ПОСЛЕ ВХОДА =====
    wait_for_captcha_to_disappear(brow)
    
    # 4. Кнопка "Добавить компанию"
    try:
        add_company_btn = brow.find_element(By.XPATH, "//*[@id='profile_wrapper']/div[3]/nav/div/div[2]/div/div[2]/a[1]")
        add_company_btn.click()
        print("Нажата кнопка 'Добавить компанию'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить компанию' / yp.ru: {e}")
        pass
    
    # 5. Выбор региона
    try:
        region_btn = brow.find_element(By.XPATH, "//*[@id='ac_companyCreateForm']/div[1]/div[2]/div[1]/div[2]")
        region_btn.click()
        print("Открыт список регионов")
        sleep(2)
        
        region_found = False
        region_items = brow.find_elements(By.XPATH, "//div[@class='ui_dropdown_wrapper']//a[@class='reg_link']")
        for item in region_items:
            item_text = item.text.strip()
            if cityr and cityr.lower() in item_text.lower():
                item.click()
                region_found = True
                print(f"Выбран регион: {item_text}")
                sleep(1)
                break
        
        if not region_found:
            print(f"Регион '{cityr}' не найден, выбираем Москву")
            for item in region_items:
                if "Москва" in item.text:
                    item.click()
                    print("Выбрана Москва")
                    break
    except Exception as e:
        print(f"Ошибка выбора региона / yp.ru: {e}")
        pass
    
    # 6. Название
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='ac_companyCreateForm']/div[1]/div[2]/label[2]/div[2]/input")
        elem.clear()
        elem.send_keys(namecl)
        print("Название заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название / yp.ru: {e}")
        pass
    
    # 7. Рубрика
    try:
        rubric_btn = brow.find_element(By.XPATH, "//*[@id='main_rubric_wrapper']/div[2]")
        rubric_btn.click()
        print("Открыт список рубрик")
        sleep(2)
        
        medicine_rubric = brow.find_element(By.XPATH, "//*[@id='js_rubrics_form']/div/div[1]/ul/li[11]/label/em")
        medicine_rubric.click()
        print("Выбрана рубрика: Медицина, красота, здоровье")
        sleep(1)
        
        clinic_rubric = brow.find_element(By.XPATH, "//*[@id='js_rubrics_form']/div/div[1]/ul/li[11]/ul/li[3]/label/em")
        clinic_rubric.click()
        print("Выбрана подрубрика: Клиники, медицинские центры, лечебные учреждения")
        sleep(1)
        
        try:
            final_rubric = brow.find_element(By.XPATH, "//*[@id='js_rubrics_form']/div/div[1]/ul/li[11]/ul/li[3]/ul/li[6]/label/em")
            final_rubric.click()
            print("Выбрана конечная категория")
            sleep(1)
        except:
            print("Конечная категория не найдена, пропускаем")
        
        try:
            done_btn = brow.find_element(By.XPATH, "//button[contains(@class, 'ui_accept_select_multiple')]")
            done_btn.click()
            print("Нажата кнопка 'Готово'")
            sleep(1)
        except:
            pass
            
    except Exception as e:
        print(f"Ошибка выбора рубрики / yp.ru: {e}")
        pass
    
    # 8. Адрес
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='ac_addressWrapper']/div[2]/input")
        elem.clear()
        elem.send_keys(f"{city}, {street}, {home}")
        print("Адрес заполнен")
        sleep(1)
        
        try:
            first_address = brow.find_element(By.XPATH, "/html/body/div[5]/div/div[1]/ul/li[1]/a")
            first_address.click()
            print("Выбран первый вариант адреса")
            sleep(1)
        except:
            pass
    except Exception as e:
        print(f"Ошибка: поле адрес / yp.ru: {e}")
        pass
    
    # 9. Выбор второго элемента из списка
    try:
        second_item = brow.find_element(By.XPATH, "/html/body/div[5]/div/div[1]/ul/li[1]/a")
        second_item.click()
        print("Выбран второй элемент из списка")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора элемента / yp.ru: {e}")
        pass
    
    # 10. Описание клиники
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='ac_companyCreateForm']/div[1]/div[2]/label[3]/div/textarea")
        elem.clear()
        elem.send_keys(desc)
        print("Описание клиники заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / yp.ru: {e}")
        pass
    
    # 11. Телефон
    try:
        clean_phone = re.sub(r'\D', '', numclinic)
        if clean_phone.startswith('8'):
            clean_phone = clean_phone[1:]
        elif clean_phone.startswith('7'):
            clean_phone = clean_phone[1:]
        
        elem = brow.find_element(By.XPATH, "//*[@id='ac_companyCreateForm']/div[2]/div[2]/label[1]/div[2]/input")
        elem.clear()
        elem.send_keys(clean_phone)
        print(f"Телефон заполнен: {clean_phone}")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле телефон / yp.ru: {e}")
        pass
    
    # 12. Email
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='ac_companyCreateForm']/div[2]/div[2]/label[3]/div[2]/input")
        elem.clear()
        elem.send_keys(mail)
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / yp.ru: {e}")
        pass
    
    # 13. Сайт (URL)
    try:
        elem = brow.find_element(By.XPATH, "//*[@id='ac_companyCreateForm']/div[2]/div[2]/label[4]/div[2]/input")
        elem.clear()
        elem.send_keys(url)
        print("URL сайта заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле URL / yp.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / yp.ru")
    return 1