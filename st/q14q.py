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
            w="https://omsk.spravka.me/add/firm"
    # brow.get(url=w)
    brow.get(url="https://www.doski.ru/post.php#")
    
    def inp(xpa,param):
        try:
            zz=brow.find_element(By.XPATH, xpa)
            zz.send_keys(param)
            sleep(1)
        except Exception:
            print(f"Ошибка: {param} /doski.ru")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
            sleep(1)
        except Exception:
            print(f"Ошибка: click{ic} /doski.ru")
            pass
    sleep(1)
    cclick("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[1]/td[2]/a")
    sleep(0.5)
    cclick("/html/body/div/div/table/tbody/tr[2]/td[1]/table/tbody/tr[8]/td")
    sleep(0.5)
    cclick("/html/body/div/div/table/tbody/tr[2]/td[2]/table/tbody/tr/td/table/tbody/tr[8]/td")
    sleep(0.5)
    cclick("/html/body/div/div/table/tbody/tr[2]/td[2]/table/tbody/tr/td[2]/table/tbody/tr[1]/td")
    sleep(0.5)

    cclick("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[4]/td[2]/a")
    sleep(0.5)
    inp("/html/body/div/div/table/tbody/tr[1]/td[2]/input",city)
    cclick("/html/body/div/div/table/tbody/tr[1]/td[2]/a")
    sleep(0.5)
    try:
        ii=2
        while ii!=10:
            if city in brow.find_element(By.XPATH, f"/html/body/div/div/table/tbody/tr[3]/td/table/tbody/tr/td[2]/table/tbody/tr[{str(ii)}]/td/label").text:
                cclick(f"/html/body/div/div/table/tbody/tr[3]/td/table/tbody/tr/td[2]/table/tbody/tr[{str(ii)}]/td/input")
                sleep(0.5)
                cclick("/html/body/div/div/table/tbody/tr[3]/td/table/tbody/tr/td[2]/p/a")
            ii=ii+1
        # brow.find_element(By.XPATH, "").click()
    except Exception:
        try:
            inp("/html/body/div/div/table/tbody/tr[1]/td[2]/input")
            cclick("/html/body/div/div/table/tbody/tr[1]/td[2]/a")
            sleep(0.5)
            cclick("/html/body/div/div/table/tbody/tr[3]/td/table/tbody/tr/td[2]/table/tbody/tr[2]/td/input")
            sleep(0.5)
            cclick("/html/body/div/div/table/tbody/tr[3]/td/table/tbody/tr/td[2]/p/a")
        except Exception:
            print(f"Ошибка: city{ic} /doski.ru")
            pass
        pass
    cclick("//*[@id=\"ptp2\"]")
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[6]/td[2]/span[1]/input",namecl)
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[7]/td[2]/span[1]/input",i)
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[8]/td[2]/span[1]/input",mail)
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[9]/td[2]/span[1]/input[2]",numn)
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[10]/td[2]/span[1]/input",namecl)
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[11]/td[2]/span[1]/textarea",desc)
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[12]/td[2]/span[1]/input[2]",adress)
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[13]/td[2]/span[1]/input","99")
    inp("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[14]/td[2]/span[1]/input",passw)
    cclick("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[16]/td[2]/input[2]")
    sleep(0.5)
    cclick("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[12]/td[2]/div[3]/div/ul/li[1]/a/u")
    sleep(0.5)
    cclick("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[16]/td[2]/input[2]")
    if "Заголовок объявлен" in brow.find_element(By.XPATH, f"//*[@id=\"sbj_er\"]").text:
        try:
            zz=brow.find_element(By.XPATH, "//*[@id=\"sbj\"]")
            zz.clear()
            zz.send_keys("Клиника помощи "+namecl)
            sleep(1)
            cclick("/html/body/table/tbody/tr/td[2]/table/tbody/tr[2]/td/form/table/tbody/tr[16]/td[2]/input[2]")
        except Exception:
            print(f"Ошибка: {namecl} /doski.ru")
            pass
        




    
    