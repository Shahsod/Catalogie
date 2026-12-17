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
    uuu = None
    
    for q in wwww:
        if "spravka.me" in q or "17" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://omsk.spravka.me/add/firm"
    brow.get(url=w)
    
    # Ожидание решения капчи с обновлением страницы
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
            print(f"Ошибка: {param} /spravka.me")
            pass
    
    def cclick(xpa):
        global ic
        ic=ic+1
        try:
            brow.find_element(By.XPATH, xpa).click()
        except Exception:
            print(f"Ошибка: click{ic} /spravka.me")
            pass
    
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div/div[3]/form/textarea[1]")
        zz.click()
        zz.send_keys(city)
    except Exception:
        print("Ошибка: переход1 /spravka.me")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/div/div[3]/form/div[2]/div/input[1]").click()
    except Exception:
        print("Ошибка: переход2 /spravka.me")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div/div[3]/form/textarea[2]").text
        zz=zz.replace('\'', '')
        zz=zz.lower()
        if zz=="moskva":
            zz="moscow"
        print(zz)
        uuu = f"https://{zz}.spravka.me/add/firm"
        brow.get(url=uuu)
        
        # Ожидание решения капчи с обновлением страницы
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
        
        sleep(0.5)
        if "Страница не найден" in brow.find_element(By.XPATH, "/html/body/div[1]/div[2]/div/div/div/h1").text:
            uuu = f"https://moscow.spravka.me/add/firm"
            brow.get(url=uuu)
            
            # Ожидание решения капчи с обновлением страницы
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
                
    except Exception:
        print("Ошибка: переход3 /spravka.me")
        pass
    
    # НОВЫЙ КОД ДЛЯ ВЫБОРА РЕГИОНА И ГОРОДА
    try:
        sleep(1)
        cclick("//*[@id=\"header\"]/div[5]/a")
        sleep(1)
        
        try:
            region_xpath = f"//div[contains(@class, 'cities-list-spoiler-button') and contains(text(), '{cityr}')]"
            brow.find_element(By.XPATH, region_xpath).click()
        except Exception:
            print(f"Область '{cityr}' не найдена, пробуем через перебор /spravka.me")
            all_regions = brow.find_elements(By.XPATH, "//div[contains(@class, 'cities-list-spoiler-button')]")
            found = False
            for region in all_regions:
                if cityr.lower() in region.text.lower():
                    region.click()
                    found = True
                    break
            if not found:
                print(f"Область '{cityr}' не найдена в списке /spravka.me")
                cclick("//div[contains(@class, 'cities-list-spoiler-button')][1]")
        
        sleep(1)
        
        try:
            city_xpath = f"//a[contains(@class, 'cities-list-link') and contains(text(), '{city}')]"
            brow.find_element(By.XPATH, city_xpath).click()
        except Exception:
            print(f"Город '{city}' не найден, пробуем через перебор /spravka.me")
            all_cities = brow.find_elements(By.XPATH, "//a[contains(@class, 'cities-list-link')]")
            found = False
            for city_link in all_cities:
                if city.lower() in city_link.text.lower():
                    city_link.click()
                    found = True
                    break
            if not found:
                print(f"Город '{city}' не найден в списке /spravka.me")
                brow.get(url=w)
    except Exception:
        print("Ошибка при выборе региона/города /spravka.me")
        pass
    
    try:
        sleep(1)
        cclick("//*[@id=\"header\"]/div[4]/a")
        sleep(2)
    except Exception:
        print("Ошибка при нажатии кнопки 'Добавить компанию' /spravka.me")
        pass
    
    def main():
        sleep(2)
        try:
            brow.find_element(By.XPATH, f"/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[2]/div[1]/select[1]/option[contains(text(),'{cityr}')]").click()
        except Exception:
            try:
                brow.find_element(By.XPATH, f"/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[2]/div[1]/select[1]/option[contains(text(),'Воронежская область')]").click()
            except Exception:
                print("Ошибка: xp /spravka.me")
                pass
            pass
        sleep(0.5)
        try:
            brow.find_element(By.XPATH, f"/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[2]/div[1]/select[2]/option[contains(text(),'{city}')]").click()
        except Exception:
            try:
                brow.find_element(By.XPATH, f"/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[2]/div[1]/select[2]/option[1]").click()
            except Exception:
                print("Ошибка: xp /spravka.me")
                pass
            pass
        cclick("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[6]/input[2]")
        cclick("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[5]/div[1]/select[1]/option[8]")
        sleep(1)
        cclick("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[5]/div[1]/select[2]/option[193]")
        sleep(1)
        cclick("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[5]/div[1]/input")
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[1]/input",namecl)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[2]/input",tupecl)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[3]/input",unamecl)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[4]/textarea",desc)
        try:
            zz=brow.find_element(By.XPATH, "/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[1]/div[6]/div[1]/input")
            zz.clear()
            zz.send_keys(keysl)
            zz.send_keys(Keys.ENTER)
        except Exception:
            print("Ошибка: keysl /spravka.me")
            pass
        inp("//*[@id=\"firm-postal\"]",ind)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[2]/div[3]/input",street)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[2]/div[4]/input",home)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[3]/div[1]/input[1]",numclinic)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[3]/div[2]/input[1]",url)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[3]/div[3]/input[1]",mail)
        inp("//*[@id=\"worktimestring\"]",timework)
        inp("/html/body/div[1]/div[2]/div/div/div/div/div/div/form/div[5]/div[2]/input",mail)
        cclick("//*[@id=\"persinfo\"]")
        sleep(0.3)
    
    main()
    sleep(1)
    cclick("//*[@id=\"edit-submit\"]")
    sleep(5)
    if uuu:
        brow.get(url=uuu)
        sleep(1)
        cclick("//*[@id=\"edit-submit\"]")
    sleep(2)
    cclick("/html/body/div[1]/div[1]/div/header/div/ul/li[1]/a")
    sleep(3)
    cclick("/html/body/div[1]/div[2]/div/div/main/div/div/ul/li[1]/a")
    sleep(2)
    
    print("Готово")