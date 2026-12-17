import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import time

ic=0

def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    br=brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)

def wait_for_captcha_to_disappear(brow, timeout=300):
    """
    Ожидает исчезновения капчи (слайдера) с сайта spravochnik.city.
    Капча определяется по наличию элементов: .captcha, .rangeslider, .slider
    """
    try:
        captcha_present = False
        
        # Проверяем наличие капчи по нескольким признакам
        try:
            captcha_element = brow.find_element(By.CLASS_NAME, "captcha")
            if captcha_element:
                captcha_present = True
                print("⚠️ Обнаружена капча (слайдер)! Ожидаем решения...")
        except:
            pass
        
        if not captcha_present:
            try:
                slider = brow.find_element(By.CLASS_NAME, "slider")
                if slider:
                    captcha_present = True
                    print("⚠️ Обнаружена капча (слайдер)! Ожидаем решения...")
            except:
                pass
        
        if not captcha_present:
            try:
                rangeslider = brow.find_element(By.CLASS_NAME, "rangeslider")
                if rangeslider:
                    captcha_present = True
                    print("⚠️ Обнаружена капча (слайдер)! Ожидаем решения...")
            except:
                pass
        
        if captcha_present:
            print("⏳ Пожалуйста, передвиньте бегунок на 100% (максимум 300 секунд)...")
            
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    # Проверяем, исчезла ли капча
                    captcha_check = brow.find_elements(By.CLASS_NAME, "captcha")
                    if not captcha_check:
                        print("✅ Капча решена! Продолжаем...")
                        sleep(2)
                        return True
                    
                    # Проверяем, не исчез ли слайдер
                    slider_check = brow.find_elements(By.CLASS_NAME, "slider")
                    if not slider_check:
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

def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    wwww=notwww.split("\n")
    
    for q in wwww:
        if "spravka.me" in q or "50" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://spravochnik.city/add"
    
    brow.get(url=w)
    sleep(3)
    
    # ===== ЖДЕМ ИСЧЕЗНОВЕНИЯ КАПЧИ =====
    wait_for_captcha_to_disappear(brow)
    
    def inp(xpa,param):
        try:
            zz=brow.find_element(By.XPATH, xpa)
            zz.clear()
            zz.send_keys(param)
        except Exception:
            print(f"Ошибка: {param} /spravochnik.city")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /spravochnik.city")
            pass
    sleep(1)
    
    inp("/html/body/div/main/div/div/form/div[1]/div[1]/input",namecl)
    inp("/html/body/div/main/div/div/form/div[1]/div[2]/input",tupecl)
    inp("/html/body/div/main/div/div/form/div[1]/div[3]/input",unamecl)
    inp("/html/body/div/main/div/div/form/div[1]/div[4]/textarea",desc)

    cclick("/html/body/div/main/div/div/form/div[1]/div[5]/select/option[9]")
    sleep(1)
    cclick("/html/body/div/main/div/div/form/div[1]/div[5]/div[1]/select[1]/option[40]")
    sleep(1)
    cclick("/html/body/div/main/div/div/form/div[1]/div[5]/button")

    try:
        zz=brow.find_element(By.XPATH, "/html/body/div/main/div/div/form/div[1]/div[6]/input")
        zz.clear()
        zz.send_keys(keysl)
        zz.send_keys(Keys.ENTER)
    except Exception:
        print("Ошибка: keysl /spravochnik.city")
        pass
    
    try:
        sleep(1)
        brow.find_element(By.XPATH, f"/html/body/div/main/div/div/form/div[2]/div[1]/select/option[contains(text(),'{cityr}')]").click()
        sleep(1)
        brow.find_element(By.XPATH, f"/html/body/div/main/div/div/form/div[2]/div[2]/div[1]/select/option[contains(text(),'{city}')]").click()
    except Exception:
        try:
            sleep(1)
            brow.find_element(By.XPATH, f"/html/body/div/main/div/div/form/div[2]/div[1]/select/option[5]").click()
            sleep(1)
            brow.find_element(By.XPATH, f"/html/body/div/main/div/div/form/div[2]/div[2]/div[1]/select/option[2]").click()
        except Exception:
            print("Ошибка: xp /spravochnik.city")
            pass
        pass

    inp("/html/body/div[1]/main/div/div/form/div[2]/div[4]/input",ind)
    inp("/html/body/div[1]/main/div/div/form/div[2]/div[5]/input",street)
    inp("/html/body/div[1]/main/div/div/form/div[2]/div[6]/input",home)
    inp("/html/body/div[1]/main/div/div/form/div[3]/div[1]/div[1]/table/tbody/tr/td[1]/div/input",numclinic)
    inp("/html/body/div[1]/main/div/div/form/div[3]/div[3]/div[1]/table/tbody/tr/td[1]/div/input",mail)
    inp("/html/body/div[1]/main/div/div/form/div[3]/div[4]/div[1]/table/tbody/tr/td[1]/div/input",url)

    try:
        img=f"{os.getcwd()}\logos\{mail.split('@')[1]}.jpg"
        brow.find_element(By.XPATH,"/html/body/div[1]/main/div/div/form/div[4]/div[2]/input[2]").send_keys(img)
    except Exception as ex:
        print("Ошибка: photo /spravochnik.city "+str(ex))
        pass

    inp("/html/body/div[1]/main/div/div/form/div[5]/div[1]/input",mail)
    inp("/html/body/div[1]/main/div/div/form/div[5]/div[2]/input",passw)
    inp("/html/body/div[1]/main/div/div/form/div[5]/div[3]/input",passw)

    cclick("/html/body/div[1]/main/div/div/form/div[5]/div[4]/label/input")
    cclick("/html/body/div[1]/main/div/div/form/div[5]/div[5]/label/input")