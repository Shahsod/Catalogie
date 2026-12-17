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
        if "orgpage" in q or "11" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w="https://www.orgpage.ru/Cabinet/Create/"
    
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
    
    # Вспомогательные функции
    def inp(xpath, param):
        try:
            elem = brow.find_element(By.XPATH, xpath)
            elem.clear()
            elem.send_keys(param)
        except Exception:
            print(f"Ошибка: {xpath}")
            pass
    
    def click(xpath):
        try:
            brow.find_element(By.XPATH, xpath).click()
        except Exception:
            print(f"Ошибка клика: {xpath}")
            pass
    
    # 1. Название клиники/компании
    inp("//*[@id='create_company_form']/div[2]/div[2]/div/input", namecl)
    
    # 2. Краткое описание
    inp("//*[@id='CatalogDescription']", tupecl if tupecl else desc[:150])
    
    # 3. Город
    inp("//*[@id='create_company_form']/div[4]/div[1]/div[1]/div[2]/input", city)
    
    # 4. Улица, номер дома - через запятую
    address = f"{street}, {home}"
    inp("//*[@id='create_company_form']/div[4]/div[2]/div/input", address)
    
    # 5. Телефон - код города (3 цифры) и номер (7 цифр)
    if numpl:
        numpl_clean = ''.join(filter(str.isdigit, numpl))
        
        if len(numpl_clean) >= 10:
            phone_prefix = numpl_clean[0:3]
            phone_suffix = numpl_clean[3:10]
            inp("//*[@id='create_company_form']/div[5]/div[1]/div/div[3]/input", phone_prefix)
            inp("//*[@id='create_company_form']/div[5]/div[1]/div/div[5]/input", phone_suffix)
        else:
            print(f"Неверный формат телефона: {numpl}")
    
    # 7. Описание клиники
    inp("//*[@id='FullDescription']", desc)
    
    # 8. Выбор рубрики
    try:
        click("//*[@id='create_company_form']/div[8]/div[1]/div[2]/input")
        sleep(2)
        click("//*[@id='create_company_form']/div[8]/div[1]/div[2]/div[2]/div/div/ul/li[2]/a")
        sleep(2)
        click("//*[@id='rubrick-popup']/div/div/div[2]/ul/li[10]/a")
        sleep(2)
        click("//*[@id='rubrick-popup']/div/div/div[2]/ul/li[46]/a")
        sleep(2)
        click("//*[@id='rubrick-popup']/div/div/div[2]/ul/li[3]/a")
        sleep(2)
        print("Рубрика успешно выбрана")
    except Exception as e:
        print(f"Ошибка выбора рубрики: {e}")
        pass
    
    sleep(2)
    print("Готово")
    return 1