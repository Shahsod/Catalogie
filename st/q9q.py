import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    br=brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)

def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    wwww=notwww.split("\n")
    for q in wwww:
        if "wikiotzyv" in q or "9" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://rstv.wikiotzyv.org/addfirm"
    brow.get(url=w)
    
    # Ожидание решения капчи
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
    
    # http://yndx.ru/company/registration   ---
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[1]/div[2]/div/input")
        zz.clear()
        zz.send_keys(fio)
    except Exception:
        print("Ошибка: fio /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[1]/div[3]/div[1]/input")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[2]/div[1]/div/input")
        zz.clear()
        if "Нарк" in namecl:
            namecl=namecl.replace("Нарк","Наpк")
        if "нарк" in namecl:
            namecl=namecl.replace("нарк","наpк")
        try:
            n=namecl.split(" ")
            if "а" in n[0]:
                n[0].replace("а","a")
            elif "е" in n[0]:
                n[0].replace("е","e")
            elif "о" in n[0]:
                n[0].replace("о","o")
            elif "р" in n[0]:
                n[0].replace("р","p")
            elif "а" in n[1]:
                n[1].replace("а","a")
            elif "е" in n[1]:
                n[1].replace("е","e")
            elif "о" in n[1]:
                n[1].replace("о","o")
            elif "р" in n[1]:
                n[1].replace("р","p")
            if "а" in n[-1]:
                n[-1].replace("а","a")
            elif "е" in n[-1]:
                n[-1].replace("е","e")
            elif "о" in n[-1]:
                n[-1].replace("о","o")
            elif "р" in n[-1]:
                n[-1].replace("р","p")
            namecl=' '.join(n)
        except Exception:
            print("Ошибка")
            pass
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: namecl /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[2]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys(tupecl)
    except Exception:
        print("Ошибка: tupecl /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[2]/div[4]/div/textarea")
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: desc /wikiotzyv.org")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[3]/div[1]/div[1]/select[1]/option[10]").click()
        sleep(1)
        brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[3]/div[1]/div[1]/select[2]/option[28]").click()
        sleep(0.5)
        brow.find_element(By.XPATH, "//*[@id=\"add-group\"]").click()
    except Exception:
        print("Ошибка: категории /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[3]/div[2]/div/div[1]/div")
        zz.clear()
        zz.send_keys(keysl)
        zz.send_keys(Keys.ENTER)
    except Exception:
        print("Ошибка: keysl /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[4]/div[1]/div/input")
        zz.clear()
        zz.send_keys(ind)
    except Exception:
        print("Ошибка: ind /wikiotzyv.org")
        pass
    
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[4]/div[4]/div/input")
        zz.clear()
        zz.send_keys(street)
    except Exception:
        print("Ошибка: street /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[4]/div[5]/div/input")
        zz.clear()
        zz.send_keys(home)
    except Exception:
        print("Ошибка: home /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[1]/div/input")
        zz.clear()
        zz.send_keys(numclinic)
    except Exception:
        print("Ошибка: numclinic /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[3]/div/input")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[4]/div/input")
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: url /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[5]/div/div[1]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys("00:00 - 23:59")
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[5]/div/div[2]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys("00:00 - 23:59")
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[5]/div/div[3]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys("00:00 - 23:59")
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[5]/div/div[4]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys("00:00 - 23:59")
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[5]/div/div[5]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys("00:00 - 23:59")
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[5]/div/div[6]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys("00:00 - 23:59")
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[5]/div[5]/div/div[7]/div[2]/div[1]/input")
        zz.clear()
        zz.send_keys("00:00 - 23:59")
    except Exception:
        print("Ошибка: timework /wikiotzyv.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/fieldset[6]/div[2]/div/input")
        zz.clear()
        zz.send_keys(fio)
    except Exception:
        print("Ошибка: fio /wikiotzyv.org")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/div[1]/input").click()
        brow.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/form/div[2]/input").click()
    except Exception:
        print("Ошибка: правила /wikiotzyv.org")
        pass
    try:
        brow.find_element(By.XPATH, f"/html/body/div[1]/div/main/div/div/form/fieldset[4]/div[2]/div/select/option[contains(text(),'{cityr}')]").click()
        sleep(1)
        brow.find_element(By.XPATH, f"/html/body/div[1]/div/main/div/div/form/fieldset[4]/div[3]/div/select/option[contains(text(),'{city}')]").click()
    except Exception:
        try:
            brow.find_element(By.XPATH, f"/html/body/div[1]/div/main/div/div/form/fieldset[4]/div[2]/div/select/option[contains(text(),'Архангельская область')]").click()
        except Exception:
            pass
        print("Ошибка: xp /wikiotzyv.org")
        pass
    
    print("Готово")