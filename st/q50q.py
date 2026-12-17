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
        if "eadres" in q or "12" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://eadres.ru/advertise"
    
    brow.get(url="http://xn--80aale8ch.xn--p1ai/%D0%B4%D0%BE%D0%B1%D0%B0%D0%B2%D0%B8%D1%82%D1%8C-%D1%84%D0%B8%D1%80%D0%BC%D1%83")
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
            print(f"Ошибка: {param} /адреса.рф")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /адреса.рф")
            pass
    
    # --добавление
    cclick("/html/body/form/table/tbody/tr/td/table[1]/tbody/tr/td[2]/select/option[10]")
    sleep(1)
    cclick("/html/body/form/table/tbody/tr/td/div[1]/table/tbody/tr/td[2]/select/option[41]")
    inp("/html/body/form/table/tbody/tr/td/table[2]/tbody/tr[1]/td[2]/input",namecl)
    inp("/html/body/form/table/tbody/tr/td/table[2]/tbody/tr[2]/td[2]/input",ind)
    try:
        brow.find_element(By.XPATH, f"/html/body/form/table/tbody/tr/td/table[2]/tbody/tr[4]/td[2]/select/option[contains(text(),'{city}')]").click()
    except Exception:
        try:
            brow.find_element(By.XPATH, f"/html/body/form/table/tbody/tr/td/table[2]/tbody/tr[4]/td[2]/select/option[4]").click()
        except Exception:
            print("Ошибка: city /адреса.рф")
            pass
        pass
    
    cclick("/html/body/form/table/tbody/tr/td/div[2]/table[1]/tbody/tr/td[2]/select/option[2]")
    cclick("/html/body/form/table/tbody/tr/td/div[2]/table[2]/tbody/tr/td[2]/select/option[3]")
    cclick("/html/body/form/table/tbody/tr/td/div[2]/table/tbody/tr/td[2]/select/option[3]")
    inp("/html/body/form/table/tbody/tr/td/table[3]/tbody/tr[1]/td[2]/input",street)
    inp("/html/body/form/table/tbody/tr/td/table[3]/tbody/tr[2]/td[2]/input",home)
    inp("/html/body/form/table/tbody/tr/td/div[3]/table/tbody/tr/td[2]/input[2]",numcodcity)
    inp("/html/body/form/table/tbody/tr/td/div[3]/table/tbody/tr/td[2]/input[3]",numclshot)
    inp("/html/body/form/table/tbody/tr/td/table[6]/tbody/tr[1]/td[2]/input",url)
    inp("/html/body/form/table/tbody/tr/td/table[6]/tbody/tr[2]/td[2]/input",mail)
    inp("/html/body/form/table/tbody/tr/td/table[6]/tbody/tr[4]/td[2]/textarea",tupecl)
    inp("/html/body/form/table/tbody/tr/td/table[6]/tbody/tr[5]/td[2]/textarea",desc)
    inp("/html/body/form/table/tbody/tr/td/table[6]/tbody/tr[6]/td[2]/input[2]","48")
    
    print("Готово")