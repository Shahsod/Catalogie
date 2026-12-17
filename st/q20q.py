import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

ic=0
def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    br=brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)

def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    wwww=notwww.split("\n")
    for q in wwww:
        if "opt-union" in q or "20" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://www.opt-union.ru/registration/"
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
    
    def inp(xpa,param):
        try:
            zz=brow.find_element(By.XPATH, xpa)
            zz.clear()
            zz.send_keys(param)
        except Exception:
            print(f"Ошибка: {param} /opt-union.ru")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /opt-union.ru")
            pass
    
    try:
        zz=brow.find_element(By.NAME, "Registration[email]")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail /opt-union.ru")
        pass
    try:
        zz=brow.find_element(By.NAME, "Registration[password]")
        zz.clear()
        zz.send_keys(passw)
    except Exception:
        print("Ошибка: passw /opt-union.ru")
        pass
    try:
        zz=brow.find_element(By.NAME, "Registration[company]")
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: namecl /opt-union.ru")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/div/div/div[3]/table/tbody/tr[2]/td[3]/div[1]/form/fieldset[2]/table/tbody/tr[2]/td[2]/select/option[34]").click()
        brow.find_element(By.XPATH, f"/html/body/div/div/div[3]/table/tbody/tr[2]/td[3]/div[1]/form/fieldset[2]/table/tbody/tr[3]/td[2]/select/option[contains(text(),'{cityr}')]").click()
    except Exception:
        try:
            brow.find_element(By.XPATH, f"/html/body/div/div/div[3]/table/tbody/tr[2]/td[3]/div[1]/form/fieldset[2]/table/tbody/tr[3]/td[2]/select/option[contains(text(),'Воронежская область')]").click()
        except Exception:
            print("Ошибка: city /opt-union.ru")
            pass
        pass
    try:
        zz=brow.find_element(By.NAME, "Registration[city]")
        zz.clear()
        zz.send_keys(city)
    except Exception:
        print("Ошибка: city /opt-union.ru")
        pass
    
    print("Готово")
    # cclick("/html/body/div/div/div[3]/table/tbody/tr[2]/td[3]/div[1]/form/fieldset[2]/table/tbody/tr[7]/td[2]/input")
    # brow.get(url="https://www.opt-union.ru/auth.php")
    # inp("/html/body/div/div/div[3]/table/tbody/tr[2]/td[3]/table/tbody/tr/td/form/fieldset/table/tbody/tr[1]/td[2]/input",mail)
    # inp("/html/body/div/div/div[3]/table/tbody/tr[2]/td[3]/table/tbody/tr/td/form/fieldset/table/tbody/tr[2]/td[2]/input",mail)
    # cclick("/html/body/div/div/div[3]/table/tbody/tr[2]/td[3]/table/tbody/tr/td/form/fieldset/table/tbody/tr[4]/td[2]/input")
    