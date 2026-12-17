import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

ic=0
def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    br=brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)

def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    wwww=notwww.split("\n")
    
    for q in wwww:
        if "msk24" in q or "26" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="http://msk24.net/companies/add.html"
    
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
            print(f"Ошибка: {param} /msk24.net")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /msk24.net")
            pass
    
    # --добавление
    inp("/html/body/form/table/tbody/tr[1]/td[2]/input",namecl)
    inp("/html/body/form/table/tbody/tr[2]/td[2]/input",login)
    inp("/html/body/form/table/tbody/tr[3]/td[2]/input",passw)
    cclick("/html/body/form/table/tbody/tr[8]/td[2]/select/option[69]")
    inp("/html/body/form/table/tbody/tr[5]/td[2]/textarea",desc)
    
    try:
        img=f"{os.getcwd()}\logos\{mail.split('@')[1]}.jpg"
        brow.find_element(By.XPATH,"/html/body/form/table/tbody/tr[7]/td[2]/input").send_keys(img)
    except Exception as ex:
        print("Ошибка: photo /msk24.net "+str(ex))
        pass
    try:
        brow.find_element(By.XPATH, f"/html/body/form/table/tbody/tr[8]/td[2]/select/option[contains(text(),'{city}')]").click()
    except Exception:
        try:
            brow.find_element(By.XPATH, f"/html/body/form/table/tbody/tr[8]/td[2]/select/option[69]").click()
        except Exception:
            print("Ошибка: city /msk24.net")
            pass
        pass
    inp("/html/body/form/table/tbody/tr[9]/td[2]/textarea",ciadress)
    inp("/html/body/form/table/tbody/tr[10]/td[2]/input",numpl)
    inp("/html/body/form/table/tbody/tr[12]/td[2]/input",mail)
    inp("/html/body/form/table/tbody/tr[13]/td[2]/input",url)
    inp("/html/body/form/table/tbody/tr[14]/td[2]/input",fio)
    
    print("Готово")
    # try:
    #     zz=brow.find_element(By.XPATH, f"/html/body/div[1]/div/div/main/form/div/div[7]/div/div[1]/input")
    #     zz.send_keys(city)
    #     brow.find_element(By.XPATH, f"/html/body/div[1]/div/div/main/form/div/div[7]/div/div[2]").click()
    #     sleep(0.2)
    #     zz.click()
    # except Exception:
    #     print("Ошибка: cityr /list-org.ru")
    #     pass
    