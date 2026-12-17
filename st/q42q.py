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
    ct15(br, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind)

def ct15(brow, ur, otr1, otr2, urli, notwww, namecl, unamecl, city, cityr, ciadress, street, home, adress, numclinic, numtrue, namepers, fio, f, i, o, timework, url, mail, keysl, desc, tupecl, passw, login, numcodcity, numclshot, numn, numpl, shcir, regi, ob, bb, ind):
    wwww = notwww.split("\n")
    for q in wwww:
        if "mobisin" in q:
            w = "https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w = "https://www.mobisin.ru/"
    
    brow.set_page_load_timeout(30)
    
    try:
        brow.get(url=w)
        print("Страница загружена")
    except TimeoutException:
        print("⚠️ Таймаут загрузки страницы (30 сек). Продолжаем...")
        brow.execute_script("window.stop();")
        sleep(2)
    
    sleep(3)
    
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
    
    # 1. Кнопка "Войти"
    try:
        login_btn = brow.find_element(By.XPATH, "//*[@id='light_auth_site_link_account']/span[1]")
        login_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(2)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' / mobisin.ru: {e}")
        pass
    
    # 2. Поле для email (фиксированный email)
    try:
        email_input = brow.find_element(By.XPATH, "//*[@id='light_auth_site_box_panel']/div/form/div[2]/span[2]/span/input")
        email_input.clear()
        email_input.send_keys("crokodilov.genad@yandex.ru")
        print("Email заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле email / mobisin.ru: {e}")
        pass
    
    # 3. Поле для пароля (фиксированный пароль)
    try:
        pass_input = brow.find_element(By.XPATH, "//*[@id='light_auth_site_box_panel']/div/form/div[3]/span[2]/span/input")
        pass_input.clear()
        pass_input.send_keys("LW9Tx44d")
        print("Пароль заполнен")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле пароль / mobisin.ru: {e}")
        pass
    
    # 4. Чекбокс "Запомнить меня"
    try:
        remember_checkbox = brow.find_element(By.XPATH, "//*[@id='light_auth_site_memory_me']")
        if not remember_checkbox.is_selected():
            remember_checkbox.click()
        print("Чекбокс 'Запомнить меня' выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс 'Запомнить меня' / mobisin.ru: {e}")
        pass
    
    # 5. Кнопка "Войти" (отправить форму)
    try:
        submit_btn = brow.find_element(By.XPATH, "//*[@id='light_auth_site_box_panel']/div/form/div[5]/input")
        submit_btn.click()
        print("Нажата кнопка 'Войти'")
        sleep(4)
    except Exception as e:
        print(f"Ошибка: кнопка 'Войти' (отправить) / mobisin.ru: {e}")
        pass
    
    # 6. Кнопка "Добавить публикацию"
    try:
        add_public_btn = brow.find_element(By.XPATH, "//*[@id='box_area_btns_add_item']/div[2]/a/span")
        add_public_btn.click()
        print("Нажата кнопка 'Добавить публикацию'")
        sleep(3)
    except Exception as e:
        print(f"Ошибка: кнопка 'Добавить публикацию' / mobisin.ru: {e}")
        pass
    
    # 7. Поле "Название"
    try:
        name_input = brow.find_element(By.XPATH, "//*[@id='bk_public_create_elm_fld_name']/div[2]/input")
        name_input.clear()
        name_input.send_keys(namecl)
        print("Название заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле название / mobisin.ru: {e}")
        pass
    
    # 8. Загрузить лого (картинку) - пропускаем
    try:
        logo_btn = brow.find_element(By.XPATH, "//*[@id='bk_public_crt_elm_composite_first']/div/form/div/div[2]/div[2]/div[1]/div[3]/span[1]")
        print("Кнопка загрузки логотипа найдена (загрузка файла пропущена)")
    except Exception as e:
        print(f"Логотип не найден / mobisin.ru: {e}")
        pass
    
    # 9. Выбор категории (option[4])
    try:
        category_select = Select(brow.find_element(By.XPATH, "//*[@id='bk_public_create_elm_fld_category']/div[2]/select"))
        category_select.select_by_index(4)  # option[4]
        print("Выбрана категория: Блоги компаний")
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора категории / mobisin.ru: {e}")
        pass
    
    # 10. Краткое описание
    try:
        short_desc_input = brow.find_element(By.XPATH, "//*[@id='bk_public_create_elm_fld_short_text']/div[2]/textarea")
        short_desc_input.clear()
        short_desc_input.send_keys(desc[:500])
        print("Краткое описание заполнено")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле краткое описание / mobisin.ru: {e}")
        pass
    
    # 11. Полное описание (поле с CKEditor)
    try:
        sleep(2)
        
        # Переключаемся на iframe редактора
        iframe = brow.find_element(By.CSS_SELECTOR, "iframe.cke_wysiwyg_frame")
        brow.switch_to.frame(iframe)
        
        # Находим тело редактора и вставляем текст
        body = brow.find_element(By.TAG_NAME, "body")
        body.clear()
        body.send_keys(desc)
        print("Полное описание заполнено")
        
        # Возвращаемся обратно на страницу
        brow.switch_to.default_content()
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле полного описания (CKEditor) / mobisin.ru: {e}")
        # Альтернативный способ через JavaScript
        try:
            brow.switch_to.default_content()
            js_code = """
            var editor = CKEDITOR.instances['field_textarea_all_text_post'];
            if (editor) {
                editor.setData(arguments[0]);
            }
            """
            brow.execute_script(js_code, desc)
            print("Полное описание заполнено (через JS)")
        except Exception as e2:
            print(f"Ошибка заполнения полного описания: {e2}")
            pass
    
    # 12. Ключевые слова
    try:
        keywords_input = brow.find_element(By.XPATH, "//*[@id='bk_public_crt_elm_composite_first']/div/form/div/div[7]/div[2]/input")
        keywords_input.clear()
        keywords_input.send_keys(keysl)
        print("Ключевые слова заполнены")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: поле ключевые слова / mobisin.ru: {e}")
        pass
    
    # 13. Чекбокс
    try:
        checkbox = brow.find_element(By.XPATH, "//*[@id='bk_public_crt_elm_composite_first']/div/form/div/div[8]/div[2]/label/input")
        if not checkbox.is_selected():
            checkbox.click()
        print("Чекбокс выбран")
        sleep(1)
    except Exception as e:
        print(f"Ошибка: чекбокс / mobisin.ru: {e}")
        pass
    
    sleep(2)
    print("Готово / mobisin.ru")
    return 1