import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    br=brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)

def wait_for_yandex_captcha(brow, timeout=300):
    """
    Ожидает решения Yandex SmartCaptcha.
    Капча определяется по наличию iframe с src содержащим 'smartcaptcha.yandexcloud.net'
    """
    try:
        captcha_present = False
        
        # Проверяем наличие Yandex SmartCaptcha
        try:
            captcha_iframe = brow.find_element(By.XPATH, "//iframe[contains(@src, 'smartcaptcha.yandexcloud.net')]")
            if captcha_iframe:
                captcha_present = True
                print("⚠️ Обнаружена Yandex SmartCaptcha! Ожидаем решения...")
        except:
            pass
        
        # Проверяем наличие контейнера капчи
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
            captcha_solved = False
            
            while time.time() - start_time < timeout:
                try:
                    # Проверяем наличие поля smart-token (появляется после решения капчи)
                    token_field = brow.find_element(By.XPATH, "//input[@name='smart-token']")
                    token_value = token_field.get_attribute("value")
                    if token_value and len(token_value) > 10:
                        captcha_solved = True
                        print("✅ Капча решена! Ожидаем загрузки страницы...")
                        break
                except:
                    pass
                
                # Проверяем, не исчез ли iframe капчи
                try:
                    iframe_check = brow.find_elements(By.XPATH, "//iframe[contains(@src, 'smartcaptcha.yandexcloud.net')]")
                    if not iframe_check:
                        captcha_solved = True
                        print("✅ Капча решена! Ожидаем загрузки страницы...")
                        break
                except:
                    pass
                
                sleep(2)
            
            if captcha_solved:
                # Дополнительное ожидание после решения капчи
                print("⏳ Ожидаем полной загрузки страницы после капчи (до 10 секунд)...")
                
                # Ждем исчезновения оверлея капчи
                try:
                    WebDriverWait(brow, 10).until(
                        EC.invisibility_of_element_located((By.CLASS_NAME, "SmartCaptcha-Overlay"))
                    )
                    print("✅ Оверлей капчи исчез")
                except:
                    pass
                
                # Ждем появления основного контента
                try:
                    WebDriverWait(brow, 15).until(
                        EC.presence_of_element_located((By.XPATH, "//form[@name='newpost'] | //form[contains(@action, 'show_edit_adv')] | //input[@name='UserName']"))
                    )
                    print("✅ Страница загружена, элементы найдены")
                except TimeoutException:
                    print("⚠️ Элементы не найдены, пробуем обновить страницу...")
                    brow.refresh()
                    sleep(5)
                
                sleep(3)
                return True
            else:
                print("⏱️ Таймаут ожидания капчи (300 сек). Продолжаем...")
                return False
        else:
            print("Капча не обнаружена, продолжаем...")
            return True
            
    except Exception as e:
        print(f"Ошибка при проверке капчи: {e}")
        return True

def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    wwww=notwww.split("\n")
    for q in wwww:
        if "495ru" in q or "15" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="http://495ru.ru/q/show_edit_adv/"
    brow.get(url=w)
    sleep(3)
    
    # ===== ЖДЕМ РЕШЕНИЯ YANDEX SMARTCAPTCHA =====
    wait_for_yandex_captcha(brow, timeout=300)
    
    # http://495ru.ru/q/show_edit_adv/   ---
    try:
        brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[2]/td[2]/select/option[18]").click()
        brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[3]/td[2]/select/option[2]").click()
        brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[5]/td[2]/select/option[3]").click()
    except Exception:
        print("Ошибка: категории /495ru.ru")
        pass
    try:
        zz=brow.find_element(By.NAME, "UserName")
        zz.click()
        zz.clear()
        zz.send_keys(i)
    except Exception:
        print("Ошибка: i /495ru.ru")
        pass
    try:
        zz=brow.find_element(By.NAME, "UserEmail")
        zz.click()
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail /495ru.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[9]/td[2]/input")
        zz.click()
        zz.clear()
        zz.send_keys(numclinic)
    except Exception:
        print("Ошибка: numclinic /495ru.ru")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[12]/td[2]/a").click()
    except Exception:
        print("Ошибка:  /495ru.ru")
        pass
    try:
        brow.find_element(By.XPATH, f"/html/body/div[3]/form/table/tbody/tr[1]/td/table/tbody/tr[11]/td[2]/select/option[contains(text(),'{city}')]").click()
    except Exception:
        print("Ошибка: xp /495ru.ru")
        pass
    try:
        zz=brow.find_element(By.NAME, "Url")
        zz.click()
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: url /495ru.ru")
        pass
    
    try:
        zz=brow.find_element(By.NAME, "Header")
        zz.click()
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: namecl /495ru.ru")
        pass
    try:
        zz=brow.find_element(By.NAME, "Comment")
        zz.click()
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: desc /495ru.ru")
        pass
    try:
        zz=brow.find_element(By.NAME, "Price")
        zz.click()
        zz.clear()
        zz.send_keys("100")
    except Exception:
        print("Ошибка: цена /495ru.ru")
        pass
    
    print("Готово")