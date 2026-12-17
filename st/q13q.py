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
    cit=city
    for q in wwww:
        if "spravkarf.ru" in q or "13" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w=f"https://spravkarf.ru/"
    
    try:
        if "Архангельск" in city:
            brow.get(url="https://arhangelsk.spravkarf.ru/user/registration")
        elif "Астрахань" in city:
            brow.get(url="https://astrahan.spravkarf.ru/user/registration")
        elif "Барнаул" in city:
            brow.get(url="https://barnaul.spravkarf.ru/user/registration")
        elif "Брянск" in city:
            brow.get(url="https://bryansk.spravkarf.ru/user/registration")
        elif "Владивосток" in city:
            brow.get(url="https://vladivostok.spravkarf.ru/user/registration")
        elif "Волгоград" in city:
            brow.get(url="https://volgograd.spravkarf.ru/user/registration")
        elif "Воронеж" in city:
            brow.get(url="https://voronezh.spravkarf.ru/user/registration")
        elif "Екатеринбург" in city:
            brow.get(url="https://ekaterinburg.spravkarf.ru/user/registration")
        elif "Иваново" in city:
            brow.get(url="https://ivanovo.spravkarf.ru/user/registration")
        elif "Ижевск" in city:
            brow.get(url="https://izhevsk.spravkarf.ru/user/registration")
        elif "Иркутск" in city:
            brow.get(url="https://irkutsk.spravkarf.ru/user/registration")
        elif "Казань" in city:
            brow.get(url="https://kazan.spravkarf.ru/user/registration")
        elif "Калининград" in city:
            brow.get(url="https://kaliningrad.spravkarf.ru/user/registration")
        elif "Кемерово" in city:
            brow.get(url="https://kemerovo.spravkarf.ru/user/registration")
        elif "Киров" in city:
            brow.get(url="https://kirov.spravkarf.ru/user/registration")
        elif "Краснодар" in city:
            brow.get(url="https://krasnodar.spravkarf.ru/user/registration")
        elif "Красноярск" in city:
            brow.get(url="https://krasnoyarsk.spravkarf.ru/user/registration")
        elif "Курск" in city:
            brow.get(url="https://kursk.spravkarf.ru/user/registration")
        elif "Липецк" in city:
            brow.get(url="https://lipetsk.spravkarf.ru/user/registration")
        elif "Михайловск" in city:
            brow.get(url="https://mihaylovsk.spravkarf.ru/user/registration")
        elif "Москва" in city:
            brow.get(url="https://moscow.spravkarf.ru/user/registration")
        elif "Набережные Челны" in city:
            brow.get(url="https://naberezhnie-chelny.spravkarf.ru/user/registration")
        elif "Нижний Новгород" in city:
            brow.get(url="https://nizhniy-novgorod.spravkarf.ru/user/registration")
        elif "Новокузнецк" in city:
            brow.get(url="https://novokuznetsk.spravkarf.ru/user/registration")
        elif "Новосибирск" in city:
            brow.get(url="https://novosibirsk.spravkarf.ru/user/registration")
        elif "Омск" in city:
            brow.get(url="https://omsk.spravkarf.ru/user/registration")
        elif "Оренбург" in city:
            brow.get(url="https://orenburg.spravkarf.ru/user/registration")
        elif "Пермь" in city:
            brow.get(url="https://perm.spravkarf.ru/user/registration")
        elif "Ростов-на-Дону" in city:
            brow.get(url="https://rostov.spravkarf.ru/user/registration")
        elif "Рязань" in city:
            brow.get(url="https://ryazan.spravkarf.ru/user/registration")
        elif "Самара" in city:
            brow.get(url="https://samara.spravkarf.ru/user/registration")
        elif "Санкт-Петербург" in city:
            brow.get(url="https://sankt-peterburg.spravkarf.ru/user/registration")
        elif "Саратов" in city:
            brow.get(url="https://saratov.spravkarf.ru/user/registration")
        elif "Сочи" in city:
            brow.get(url="https://sochi.spravkarf.ru/user/registration")
        elif "Ставрополь" in city:
            brow.get(url="https://stavropol.spravkarf.ru/user/registration")
        elif "Сургут" in city:
            brow.get(url="https://surgut.spravkarf.ru/user/registration")
        elif "Тольятти" in city:
            brow.get(url="https://tolyatti.spravkarf.ru/user/registration")
        elif "Томск" in city:
            brow.get(url="https://tomsk.spravkarf.ru/user/registration")
        elif "Тула" in city:
            brow.get(url="https://tula.spravkarf.ru/user/registration")
        elif "Тюмень" in city:
            brow.get(url="https://tumen.spravkarf.ru/user/registration")
        elif "Улан-Удэ" in city:
            brow.get(url="https://ulan-ude.spravkarf.ru/user/registration")
        elif "Ульяновск" in city:
            brow.get(url="https://ulyanovsk.spravkarf.ru/user/registration")
        elif "Уфа" in city:
            brow.get(url="https://ufa.spravkarf.ru/user/registration")
        elif "Хабаровск" in city:
            brow.get(url="https://khabarovsk.spravkarf.ru/user/registration")
        elif "Чебоксары" in city:
            brow.get(url="https://cheboksary.spravkarf.ru/user/registration")
        elif "Челябинск" in city:
            brow.get(url="https://chelyabinsk.spravkarf.ru/user/registration")
        elif "Чита" in city:
            brow.get(url="https://chita.spravkarf.ru/user/registration")
        elif "Ярославль" in city:
            brow.get(url="https://yaroslavl.spravkarf.ru/user/registration")
        else:
            brow.get(url="https://ulan-ude.spravkarf.ru/user/registration")
    except Exception:
        print("Ошибка: переход /spravkarf.ru")
        pass
    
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
    
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div/div[3]/form/textarea[1]")
        zz.click()
        zz.send_keys(city)
    except Exception:
        print("Ошибка: переход1 /spravkarf.ru")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/div/div[3]/form/div[2]/div/input[1]").click()
    except Exception:
        print("Ошибка: переход2 /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div/div[3]/form/textarea[2]").text
        zz=zz.lower()
        zz=zz.replace("'", "")
        print(zz)
        brow.get(url=f"https://{zz}.spravkarf.ru/")
        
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
        
        brow.find_element(By.XPATH, "/html/body/div[1]/header/div[3]/div[2]/nav/ul/li[2]/a").click()
    except Exception:
        print("Ошибка: переход3 /spravkarf.ru")
        pass
    sleep(1)
    try:
        brow.find_element(By.XPATH, f"/html/body/div[1]/main/div/div/div[3]/form/fieldset[2]/div[1]/select/option[contains(text(),'{city}')]").click()
    except Exception:
        print("Ошибка: xp /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"title\"]")
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: namecl /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_subtitle\"]")
        zz.clear()
        zz.send_keys(tupecl)
    except Exception:
        print("Ошибка: tupecl /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_j_name\"]")
        zz.clear()
        zz.send_keys(unamecl)
    except Exception:
        print("Ошибка: unamecl /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_spec\"]")
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: desc /spravkarf.ru")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/div[1]/main/div/div/div[3]/form/fieldset[1]/div[6]/select[1]/option[11]").click()
        brow.find_element(By.XPATH, "/html/body/div[1]/main/div/div/div[3]/form/fieldset[1]/div[6]/select[2]/option[34]").click()
        brow.find_element(By.XPATH, "/html/body/div[1]/main/div/div/div[3]/form/fieldset[1]/div[6]/button").click()
    except Exception:
        print("Ошибка: категории /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/div[1]/main/div/div/div[3]/form/fieldset[1]/div[8]/div/div[1]/div")
        zz.clear()
        zz.send_keys(keysl)
        zz.send_keys(Keys.ENTER)
    except Exception:
        print("Ошибка: keysl /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_street\"]")
        zz.clear()
        zz.send_keys(street)
    except Exception:
        print("Ошибка: street /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_building\"]")
        zz.clear()
        zz.send_keys(home)
    except Exception:
        print("Ошибка: home /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_index\"]")
        zz.clear()
        zz.send_keys(ind)
    except Exception:
        print("Ошибка: ind /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_fio\"]")
        zz.clear()
        zz.send_keys(fio)
    except Exception:
        print("Ошибка: fio /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_post\"]")
        zz.clear()
        zz.send_keys("Менеджер")
    except Exception:
        print("Ошибка: Менеджер /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_phones\"]")
        zz.clear()
        zz.send_keys(numclinic)
    except Exception:
        print("Ошибка: numclinic /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_site\"]")
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: url /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_mail\"]")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail1 /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"field_sheldule\"]")
        zz.clear()
        zz.send_keys(timework)
    except Exception:
        print("Ошибка: timework /spravkarf.ru")
        pass
    try:
        zz=brow.find_element(By.XPATH, "//*[@id=\"register\"]")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail2 /spravkarf.ru")
        pass
    
    sleep(1)
    try:
        brow.find_element(By.XPATH, "//*[@id=\"agree\"]").click()
        brow.find_element(By.XPATH, "//*[@id=\"pesinfo\"]").click()
    except Exception:
        print("Ошибка: правила /spravkarf.ru")
        pass
    
    print("Готово")