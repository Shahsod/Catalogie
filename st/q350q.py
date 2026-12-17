import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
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
        if "spravka.me" in q or "50" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://www.spravkaforme.com/register"
    # brow.get(url=w)
    brow.get(url="https://www.spravkaforme.com/login")
    def inp(xpa,param):
        try:
            zz=brow.find_element(By.XPATH, xpa)
            zz.send_keys(param)
        except Exception:
            print(f"Ошибка: {param} /spravkaforme.com")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /spravkaforme.com")
            pass
    # --регистрация
    inp("/html/body/div[2]/div/form/div[1]/input",mail)
    inp("/html/body/div[2]/div/form/div[2]/input",passw)
    cclick("/html/body/div[2]/div/form/div[4]/input")
    cclick("/html/body/div[2]/div/form/div[5]/input")
    sleep(1)
    # /html/body/div[2]/div/span[1]/a
    brow.get(url="https://www.spravkaforme.com/account/add")
    # -------
    
    # --добавление
    inp("/html/body/div[2]/div/form/div[2]/input",namecl)
    inp("/html/body/div[2]/div/form/div[4]/input",unamecl)
    try:
        # brow.find_element(By.XPATH, f"/html/body/div[2]/main/div/form/div[5]/div[1]/div/select/option[contains(text(),'{cityr}')]").click()
        brow.find_element(By.XPATH, f"/html/body/div[2]/div/form/div[6]/select/optgroup[1]/option[contains(text(),'{cityr}')]").click()
        sleep(1)
        brow.find_element(By.XPATH, f"/html/body/div[2]/div/form/div[7]/select/option[contains(text(),'{city}')]").click()
    except Exception:
        print("Ошибка: xp /spravkaforme.com")
        pass
    inp("//*[@id=\"address\"]",adress)
    inp("/html/body/div[2]/div/form/div[12]/div/div[1]/input",numclinic)
    inp("/html/body/div[2]/div/form/div[14]/div/div[1]/input",mail)
    inp("/html/body/div[2]/div/form/div[16]/div/div[1]/input",url)
    cclick("/html/body/div[2]/div/form/div[20]/div/div[1]/div[1]/a[1]")
    cclick("/html/body/div[2]/div/form/div[20]/div/div[1]/div[1]/a[2]")
    cclick("/html/body/div[2]/div/form/div[20]/div/div[1]/div[1]/a[3]")
    cclick("/html/body/div[2]/div/form/div[20]/div/div[1]/div[1]/a[4]")
    cclick("/html/body/div[2]/div/form/div[20]/div/div[1]/div[1]/a[5]")
    cclick("/html/body/div[2]/div/form/div[20]/div/div[1]/div[1]/a[6]")
    cclick("/html/body/div[2]/div/form/div[20]/div/div[1]/div[1]/a[7]")
    inp("//*[@id=\"additional_info\"]",desc)
    cclick("/html/body/div[2]/div/form/div[24]/select/option[9]")
    sleep(1)
    cclick("/html/body/div[2]/div/form/div[25]/select/optgroup[5]")
    cclick("/html/body/div[2]/div/form/div[44]/input")
    try:
        img=f"{os.getcwd()}\logos\{mail.split('@')[1]}.jpg"
        brow.find_element(By.XPATH,"/html/body/div[2]/div/form/div[39]/div/div/input").send_keys(img)
    except Exception as ex:
        print("Ошибка: photo /spravkaforme.com"+str(ex))
        pass
    # -------
    
    # try:
    #     brow.find_element(By.XPATH, f"/html/body/div[2]/main/div/form/div[5]/div[1]/div/select/option[contains(text(),'{cityr}')]").click()
    #     sleep(1)
    #     brow.find_element(By.XPATH, f"/html/body/div[2]/main/div/form/div[5]/div[2]/div/select/option[contains(text(),'{city}')]").click()
    # except Exception:
    #     print("Ошибка: xp /spravka.me")
    #     pass

    # inp("/html/body/div[2]/main/div/form/div[7]/div[3]/div/input",url)
    # cclick("/html/body/div[2]/main/div/form/div[8]/div/input")

    