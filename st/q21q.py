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
        if "dbo" in q or "21" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://dbo.ru/add.html"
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
            zz.send_keys(param)
        except Exception:
            print(f"Ошибка: {param} /dbo.ru")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /dbo.ru")
            pass
    
    sleep(3)
    inp("/html/body/div/section/div/div[1]/div[2]/form/div[1]/input",namecl)

       # cclick("/html/body/div/section/div/div[1]/div[2]/form/div[2]/span/span[1]/span/span[1]")
    # try:
    #     ii=1
    #     ii2=1
    #     while ii!=15:
    #         if ii2!=84:
    #             try:
    #                 if city in brow.find_element(By.XPATH, f"/html/body/div/section/div/div[1]/div[2]/form/div[2]/select/optgroup[{str(ii2)}]/option[{str(ii)}]").text:
    #                     cclick(f"/html/body/div/section/div/div[1]/div[2]/form/div[2]/select/optgroup[{str(ii2)}]/option[{str(ii)}]")
    #             except Exception:
    #                 ii2=ii2+1
    #                 ii=1
    #                 pass
    #         else:
    #             brow.find_element(By.XPATH, "/html/body/div/section/div/div[1]/div[2]/form/div[2]/select/optgroup[71]/option[1]").click()
    #         ii=ii+1
    # except Exception:
    #     try:
    #         brow.find_element(By.XPATH, "/html/body/div/section/div/div[1]/div[2]/form/div[2]/select/optgroup[71]/option[1]").click()
    #     except Exception:
    #         print(f"Ошибка: click{ic} /dbo.ru")
    #         pass
    #     pass
    
    try:
        cclick("/html/body/div/section/div/div[1]/div[2]/form/div[2]/span")
        sleep(1)
        zz=brow.find_element(By.XPATH, "/html/body/span/span/span[1]/input")
        zz.send_keys(city[:-1])
        sleep(0.5)
        zz.send_keys(Keys.ENTER)
    except Exception as ex:
        print(f"Ошибка:  /dbo.ru: {ex}")
        pass
    sleep(0.5)
    try:
        cclick("/html/body/div/section/div/div[1]/div[2]/form/div[3]/span")
        sleep(0.5)
        zz=brow.find_element(By.XPATH, "/html/body/span/span/span[1]/input")
        zz.send_keys("Крас")
        sleep(0.5)
        zz.send_keys(Keys.ENTER)
    except Exception as ex:
        print(f"Ошибка:  /dbo.ru: {ex}")
        pass
    sleep(0.5)
    cclick("/html/body/div/section/div/div[1]/div[2]/form/div[4]/select/option[8]")
    inp("/html/body/div/section/div/div[1]/div[2]/form/div[5]/div/div[1]/input","99")
    inp("/html/body/div/section/div/div[1]/div[2]/form/div[6]/textarea",desc)
    inp("/html/body/div/section/div/div[1]/div[2]/form/div[7]/input",f"{i} {o}")
    inp("/html/body/div/section/div/div[1]/div[2]/form/div[8]/input",mail)
    inp("/html/body/div/section/div/div[1]/div[2]/form/div[9]/input",numclinic)
    inp("/html/body/div/section/div/div[1]/div[2]/form/div[10]/input",url)
    
    print("Готово")

    # try:
    #     img=f"{os.getcwd()}\logos\{mail.split('@')[1]}.jpg"
    #     brow.find_element(By.XPATH,"/html/body/div/section/div/div[1]/div[2]/form/div[11]/p[1]/input").send_keys(img)
    # except Exception as ex:
    #     print("Ошибка: photo /dbo.ru "+str(ex))
    #     pass
    




    

    
    