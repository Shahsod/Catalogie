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
    brow.get(url="https://xn--h1alffa9f.xn--80abbembcyvesfij3at4loa4ff.xn--p1ai/podat")
    
    def inp(xpa,param):
        try:
            zz=brow.find_element(By.XPATH, xpa)
            zz.send_keys(param)
        except Exception:
            print(f"Ошибка: {param} /россия.бесплатныеобъявления.рф")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /mestarf.su")
            pass
    sleep(1)
    
    inp("/html/body/main/div[1]/div/form/div[6]/div[3]/input",passw)
    sleep(1)
    cclick("/html/body/footer/div/div[1]/div")
    
    