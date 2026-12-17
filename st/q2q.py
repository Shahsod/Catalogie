import array as arr
from time import sleep
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import re

def goo(brow, z, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    br = brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct_spravka_register(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def wait_for_captcha(brow, timeout=300):
    """Ожидает решения капчи"""
    try:
        captcha_present = False
        try:
            captcha_iframe = brow.find_element(By.XPATH, "//iframe[contains(@src, 'smartcaptcha.yandexcloud.net')]")
            if captcha_iframe:
                captcha_present = True
                print("⚠️ Обнаружена Yandex SmartCaptcha! Ожидаем решения...")
        except:
            pass
        
        if not captcha_present:
            try:
                captcha_container = brow.find_element(By.CLASS_NAME, "smart-captcha")
                if captcha_container:
                    captcha_present = True
                    print("⚠️ Обнаружена Yandex SmartCaptcha! Ожидаем решения...")
            except:
                pass
        
        if captcha_present:
            print(f"⏳ Пожалуйста, решите капчу вручную (максимум {timeout} секунд)...")
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    token_field = brow.find_element(By.XPATH, "//input[@name='smart-token']")
                    token_value = token_field.get_attribute("value")
                    if token_value and len(token_value) > 10:
                        print("✅ Капча решена!")
                        sleep(2)
                        return True
                except:
                    pass
                sleep(2)
            print("⏱️ Таймаут ожидания капчи. Продолжаем...")
            return False
        else:
            print("Капча не обнаружена, продолжаем...")
            return True
    except Exception as e:
        print(f"Ошибка при проверке капчи: {e}")
        return True

def ct_spravka_register(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "spravka.city" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://spravka.city/register/company"
    
    brow.get(url=w)
    sleep(3)
    
    wait_for_captcha(brow)
    
    # 1. Кнопка "Войти"
    try:
        login_btn = brow.find_element(By.XPATH, "/html/body/div[2]/header/div/div[3]/div/button")
        login_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' / spravka.city: {e}")
        return 0
    
    # Ожидаем появления модального окна
    try:
        WebDriverWait(brow, 15).until(
            EC.presence_of_element_located((By.ID, "_r_6_-form-item"))
        )
        print("Модальное окно открыто, элементы найдены")
    except TimeoutException:
        print("⚠️ Модальное окно не открылось")
        return 0
    
    # 2. Email
    try:
        email_input = WebDriverWait(brow, 10).until(
            EC.presence_of_element_located((By.ID, "_r_6_-form-item"))
        )
        email_input.clear()
        email_input.send_keys("crokodilov.genad@yandex.ru")
        print("Email заполнен")
        sleep(0.5)
    except Exception as e:
        print(f"Ошибка: поле email / spravka.city: {e}")
        pass
    
    # 3. Пароль
    try:
        pass_input = WebDriverWait(brow, 10).until(
            EC.presence_of_element_located((By.ID, "_r_7_-form-item"))
        )
        pass_input.clear()
        pass_input.send_keys("EpaBBR0Hdl")
        print("Пароль заполнен")
        sleep(0.5)
    except Exception as e:
        print(f"Ошибка: поле пароль / spravka.city: {e}")
        pass
    
    # 4. Кнопка "Войти"
    try:
        submit_btn = brow.find_element(By.XPATH, "//button[@type='submit'][contains(text(), 'Войти')]")
        submit_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(4)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' / spravka.city: {e}")
        pass
    
    # 5. Закрываем cookie-баннер
    try:
        accept_btn = brow.find_element(By.XPATH, "/html/body/div[3]/div/div[2]/button[2]")
        accept_btn.click()
        print("Cookie-баннер закрыт")
        sleep(1)
    except Exception as e:
        print(f"Cookie-баннер не найден: {e}")
        pass
    
    # 6. Переходим на страницу создания компании
    try:
        brow.get("https://spravka.city/companies/new")
        print("Перешли на страницу создания компании")
        sleep(4)
    except Exception as e:
        print(f"Ошибка: переход /spravka.city: {e}")
        pass
    
    # Скрываем футер
    try:
        brow.execute_script("""
            var footer = document.querySelector('.FormStickyFooter-module-scss-module__HQKjIa__footer');
            if (footer) footer.style.display = 'none';
        """)
        print("Футер скрыт")
        sleep(1)
    except:
        pass
    
    # 7. Название компании
    try:
        name_input = WebDriverWait(brow, 10).until(
            EC.presence_of_element_located((By.ID, "_r_8_-form-item"))
        )
        name_input.clear()
        name_input.send_keys(namecl)
        print("Название компании заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название / spravka.city: {e}")
        pass
    
    # 8. Подзаголовок
    try:
        subtitle_input = brow.find_element(By.ID, "_r_9_-form-item")
        subtitle_input.clear()
        subtitle_input.send_keys(tupecl)
        print("Подзаголовок заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле подзаголовок / spravka.city: {e}")
        pass
    
    # 9. Категории
    try:
        category_btn = brow.find_element(By.XPATH, "//button[contains(@class, 'CategorySelect')]")
        category_btn.click()
        print("Открыт список категорий")
        sleep(1.5)
        
        categories = brow.find_elements(By.XPATH, "//div[@role='option'] | //div[@cmdk-item='']")
        for i, cat in enumerate(categories[:5]):
            if i < 5:
                cat.click()
                print(f"Выбрана категория {i+1}")
                sleep(0.5)
        
        brow.find_element(By.TAG_NAME, "body").click()
        sleep(1)
    except Exception as e:
        print(f"Ошибка: выбор категорий / spravka.city: {e}")
        pass
    
    # 10. Описание
    try:
        desc_editor = brow.find_element(By.CSS_SELECTOR, ".RichTextEditor-module-scss-module__maL1sG__prosemirror")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", desc_editor)
        sleep(0.5)
        brow.execute_script("arguments[0].focus();", desc_editor)
        sleep(0.5)
        brow.execute_script("arguments[0].innerHTML = arguments[1];", desc_editor, desc)
        print("Описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле описание / spravka.city: {e}")
        pass
    
    # 11. Город
    try:
        city_btn = brow.find_element(By.ID, "_r_e_-form-item")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", city_btn)
        sleep(0.5)
        city_btn.click()
        print("Открыт список городов")
        sleep(1.5)
        
        city_found = False
        city_items = brow.find_elements(By.XPATH, "//div[@role='option'] | //div[@cmdk-item='']")
        for item in city_items:
            item_text = item.text.strip()
            if city and city.lower() in item_text.lower():
                item.click()
                city_found = True
                print(f"Выбран город: {city}")
                sleep(1)
                break
        
        if not city_found:
            print(f"Город '{city}' не найден")
            brow.find_element(By.TAG_NAME, "body").click()
    except Exception as e:
        print(f"Ошибка: выбор города / spravka.city: {e}")
        pass
    
    # 12. Улица
    try:
        street_input = brow.find_element(By.ID, "_r_g_-form-item")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", street_input)
        sleep(0.5)
        street_input.clear()
        street_input.send_keys(street)
        print("Улица заполнена")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле улица / spravka.city: {e}")
        pass
    
    # 13. Номер дома
    try:
        home_input = brow.find_element(By.ID, "_r_h_-form-item")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", home_input)
        sleep(0.5)
        home_input.clear()
        home_input.send_keys(home)
        print("Номер дома заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле номер дома / spravka.city: {e}")
        pass
    
    # 14. Дни недели
    try:
        days_switches = brow.find_elements(By.XPATH, "//button[@role='switch']")
        for i, switch in enumerate(days_switches[:7]):
            try:
                brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", switch)
                sleep(0.3)
                if not switch.get_attribute("data-state") == "checked":
                    switch.click()
                    print(f"День {i+1} включен")
                    sleep(0.3)
            except:
                pass
    except Exception as e:
        print(f"Ошибка: настройка дней недели / spravka.city: {e}")
        pass
    
    # 15. Добавить телефон
    try:
        add_phone_btn = brow.find_element(By.XPATH, "//button[contains(text(), 'Добавить телефон')]")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_phone_btn)
        sleep(0.5)
        add_phone_btn.click()
        print("Нажата кнопка 'Добавить телефон'")
        sleep(2)
        
        # Ищем поле телефона
        phone_input = None
        try:
            phone_input = brow.find_element(By.XPATH, "//input[contains(@id, 'phone')] | //input[@type='tel' and not(@disabled)]")
        except:
            pass
        
        if not phone_input:
            try:
                phone_input = brow.find_element(By.XPATH, "//input[@placeholder='Телефон'] | //input[@placeholder='+7']")
            except:
                pass
        
        if not phone_input:
            all_inputs = brow.find_elements(By.TAG_NAME, "input")
            for inp in all_inputs:
                if inp.get_attribute("type") == "tel" or "phone" in str(inp.get_attribute("id")).lower():
                    phone_input = inp
                    break
        
        if phone_input:
            clean_phone = re.sub(r'\D', '', numclinic)
            if clean_phone.startswith('8'):
                clean_phone = clean_phone[1:]
            elif clean_phone.startswith('7'):
                clean_phone = clean_phone[1:]
            phone_input.clear()
            phone_input.send_keys(clean_phone)
            print(f"Телефон заполнен: {clean_phone}")
        else:
            print("Поле телефона не найдено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: добавление телефона / spravka.city: {e}")
        pass
    
    # 16. Добавить email
    try:
        add_email_btn = brow.find_element(By.XPATH, "//button[contains(text(), 'Добавить email')]")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_email_btn)
        sleep(0.5)
        add_email_btn.click()
        print("Нажата кнопка 'Добавить email'")
        sleep(2)
        
        email_input = None
        try:
            email_input = brow.find_element(By.XPATH, "//input[contains(@id, 'email') and not(@id='_r_6_-form-item')]")
        except:
            pass
        
        if not email_input:
            try:
                email_input = brow.find_element(By.XPATH, "//input[@placeholder='E-mail'] | //input[@placeholder='Email']")
            except:
                pass
        
        if not email_input:
            all_inputs = brow.find_elements(By.XPATH, "//input[@type='email']")
            for inp in all_inputs:
                if inp.get_attribute("id") != "_r_6_-form-item" and inp.is_enabled():
                    email_input = inp
                    break
        
        if email_input:
            email_input.clear()
            email_input.send_keys(mail)
            print(f"Email заполнен: {mail}")
        else:
            print("Поле email не найдено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: добавление email / spravka.city: {e}")
        pass
    
    # 17. Добавить сайт
    try:
        add_site_btn = brow.find_element(By.XPATH, "//button[contains(text(), 'Добавить сайт')]")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_site_btn)
        sleep(0.5)
        add_site_btn.click()
        print("Нажата кнопка 'Добавить сайт'")
        sleep(2)
        
        site_input = None
        try:
            site_input = brow.find_element(By.XPATH, "//input[contains(@id, 'site')] | //input[contains(@id, 'url')]")
        except:
            pass
        
        if not site_input:
            try:
                site_input = brow.find_element(By.XPATH, "//input[@placeholder='https://'] | //input[@placeholder='Сайт']")
            except:
                pass
        
        if not site_input:
            all_inputs = brow.find_elements(By.XPATH, "//input[@type='url']")
            if all_inputs:
                site_input = all_inputs[-1]
        
        if site_input:
            site_input.clear()
            site_input.send_keys(url)
            print(f"Сайт заполнен: {url}")
        else:
            print("Поле сайта не найдено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: добавление сайта / spravka.city: {e}")
        pass
    
    # 18. ИНН
    try:
        inn_input = brow.find_element(By.ID, "_r_m_-form-item")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", inn_input)
        sleep(0.5)
        inn_input.clear()
        inn_input.send_keys("1234567890")
        print("ИНН заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ИНН / spravka.city: {e}")
        pass
    
    # 19. ОГРН
    try:
        ogrn_input = brow.find_element(By.ID, "_r_n_-form-item")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", ogrn_input)
        sleep(0.5)
        ogrn_input.clear()
        ogrn_input.send_keys("1234567890123")
        print("ОГРН заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ОГРН / spravka.city: {e}")
        pass
    
    # 20. КПП
    try:
        kpp_input = brow.find_element(By.ID, "_r_o_-form-item")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", kpp_input)
        sleep(0.5)
        kpp_input.clear()
        kpp_input.send_keys("123456789")
        print("КПП заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле КПП / spravka.city: {e}")
        pass
    
    # 21. Юридический адрес
    try:
        legal_address = brow.find_element(By.ID, "_r_p_-form-item")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", legal_address)
        sleep(0.5)
        legal_address.clear()
        legal_address.send_keys(f"{city}, {street}, {home}")
        print("Юридический адрес заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле юридический адрес / spravka.city: {e}")
        pass
    
    # 22. Кнопка "Сохранить"
    try:
        save_btn = brow.find_element(By.XPATH, "//button[contains(text(), 'Сохранить')] | //button[@type='submit'][contains(text(), 'Сохранить')]")
        brow.execute_script("arguments[0].scrollIntoView({block: 'center'});", save_btn)
        sleep(0.5)
        save_btn.click()
        print("Нажата кнопка 'Сохранить'")
        sleep(2)
    except Exception as e:
        print(f"Кнопка 'Сохранить' не найдена: {e}")
        pass
    
    sleep(2)
    print("Готово / spravka.city (register)")
    return 1