import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
import importlib.util
import sys
import eel
import os
import pandas as pd
from openpyxl import *
from random import randint
import sqlite3
import gspread

z=0
ci=0
service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
cii=ci

loginn="log111"
eel.init("web")
chi=randint(0, 999)

@eel.expose
def tableedit(listt):
    listt=str(listt)
    gc = gspread.service_account(filename='mypy-381904-d711a944b962.json')
    sh = gc.open_by_key('1bPC4sMZPh5uRwgtIbW8GLIqZR25Sj1KcKr3_ivmzWO8')
    nametable=listt
    worksheet = sh.worksheet(nametable)
    i=0
    stopstat=0
    i2=0
    data="Добавлено 03.24"
    rostart=0
    r1=0
    r2=0
    rofin=0
    red=[]
    k=0
    dobavl=1
    no=0
    ind=0
    domen=[]
    list_of_dicts = worksheet.get_all_values()

    for r in list_of_dicts:
        if list_of_dicts[i][0]!="":
            ind=ind+1
    for iz in range(0,ind-2):
        try:
            if stopstat>30:
                break
            list_of_dicts = worksheet.get_all_values()
            rostart=0
            
            for r in list_of_dicts:
                if stopstat>30:
                    break
                if r1==0: 
                    no=0
                    try:
                        for re in red:
                            if r[0]==re:
                                no=1
                    except Exception:
                        pass
                    
                    try:
                        
                        if r[0]!="" and i!=0 and i!=1 and no==0:
                            
                            if rostart==0:
                                rostart=i
                                i2=i2+1
                                red.append(r[0])
                                k=1
                                    
                                    
                        if k==1:
                            domen.append(r)
                            
                            
                    except Exception:
                        pass
                i=i+1
            print(red)
            if no==0:
                print("dobavl "+str(dobavl))
                if dobavl==1:
                    worksheet.update(f'A{rostart+7}:G{len(domen)+rostart+7}', domen)
                    
                    worksheet.format(f"A{rostart+1}:F{len(domen)+rostart}", {
                    "backgroundColor": {
                    "red": 1,
                    "green": 1,
                    "blue": 1
                    }
                })
                    try:
                        sleep(0.5)
                        sh.values_clear(f"'{nametable}'!A{rostart+1}:G{rostart+6}")
                    except Exception:
                        sleep(5)
                        sh.values_clear(f"'{nametable}'!A{rostart+1}:G{rostart+6}")
                        pass
                    val = worksheet.acell(f'D{rostart-2}').value
                    try:
                        sleep(0.5)
                        worksheet.update(f'D{rostart+1}:D{rostart+5}', [[val],[val],[val],[val],[val]])
                    except Exception:
                        sleep(5)
                        worksheet.update(f'D{rostart+1}:D{rostart+5}', [[val],[val],[val],[val],[val]])
                        pass
                    try:
                        sleep(0.5)
                        worksheet.update(f'E{rostart+1}:E{rostart+5}', [["LW9Tx44d"],["LW9Tx44d"],["LW9Tx44d"],["LW9Tx44d"],["LW9Tx44d"]])
                    except Exception:
                        sleep(5)
                        worksheet.update(f'E{rostart+1}:E{rostart+5}', [["LW9Tx44d"],["LW9Tx44d"],["LW9Tx44d"],["LW9Tx44d"],["LW9Tx44d"]])
                        pass
            
            ddomen=""
            for d in domen:
                ddomen+=str(d)
                
            print("ddomen: "+ddomen)
            
            if "Добавл" in ddomen:
                dobavl=1
            else:
                dobavl=0
            if "https" not in ddomen:
                stopstat=31
                dobavl=0
            print("if \"Добавл\" in ddomen: "+str(dobavl))
            list_of_dicts = worksheet.get_all_values()
            ii=0
            cell_list = worksheet.findall("Готово, ссылка не активна")
            for iz in range(rostart,len(domen)+rostart):
                try:
                    sleep(0.1)
                    iz=iz+6
                    print(iz)
                    print(list_of_dicts[iz][1])
                    
                    if list_of_dicts[iz][1]=="" and dobavl==1:
                        try:
                            sleep(0.5)
                            worksheet.update(f'B{iz+1}', data)
                            worksheet.format(f"B{iz+1}:F{iz+1}", {"backgroundColor": {"red": 0.95,"green": 0.95,"blue": 0.95}})
                        except Exception:
                            sleep(5)
                            worksheet.update(f'B{iz+1}', data)
                            worksheet.format(f"B{iz+1}:F{iz+1}", {"backgroundColor": {"red": 0.95,"green": 0.95,"blue": 0.95}})
                            pass
                        break
                    if "Добав" in list_of_dicts[iz][1]  and dobavl==1:
                        try:
                            sleep(0.5)
                            worksheet.format(f"B{iz+1}:F{iz+1}", {"backgroundColor": {"red": 0.95,"green": 0.95,"blue": 0.95}})
                        except Exception:
                            sleep(5)
                            worksheet.format(f"B{iz+1}:F{iz+1}", {"backgroundColor": {"red": 0.95,"green": 0.95,"blue": 0.95}})
                            pass
                    else:
                        print("feddf")
                    
                except Exception:
                    try:
                        sleep(10)
                        iz=iz+6
                        print(iz)
                        print(list_of_dicts[iz][1])
                        
                        if list_of_dicts[iz][1]==""  and dobavl==1:
                            worksheet.update(f'B{iz+1}', data)
                            worksheet.format(f"B{iz+1}:F{iz+1}", {
                        "backgroundColor": {
                        "red": 0.95,
                        "green": 0.95,
                        "blue": 0.95
                        }
                    })
                            break
                        if "Добав" in list_of_dicts[iz][1]  and dobavl==1:
                            worksheet.format(f"B{iz+1}:F{iz+1}", {
                        "backgroundColor": {
                        "red": 0.95,
                        "green": 0.95,
                        "blue": 0.95
                        }
                    })
                    except Exception:
                        pass
                    pass
                ii=ii+1
            
            
            domen.clear()
            i=0
            k=0
        except Exception as ex:
            print("Тиблица пошла по пизде: "+str(ex))
            break


@eel.expose
def oon():
    wb = load_workbook('./st/b.xlsx')
    sheet = wb['Sheet1']
    qq = sheet['B2'].value
    print(qq)
    if int(qq)<=0:
        eel.exi()

@eel.expose
def beackupurl(urlk):
    try:
        conn=sqlite3.connect(f'{os.getcwd()}\\db1.sqlite3')
        cur=conn.cursor()
        cur.execute(f"SELECT * FROM mass")
        mass=cur.fetchall()
        for m in mass:
            if str(m[10])==str(urlk):
                nameu=str(m[1])
                cityu=str(m[2])
                cityru=str(m[3])
                fulladressu=str(m[4])
                streetu=str(m[5])
                homeu=str(m[6])
                adressu=str(m[7])
                numnu=str(m[8])
                indexu=str(m[9])
                urlu=str(m[10])
                mailu=str(m[11])
                passwu=str(m[12])
                descu=str(m[13])
                break
        cur.close()
        conn.close()
        ssts=0
        eel.beackupshurl(nameu, cityu, cityru,fulladressu,streetu, homeu, adressu,numnu,indexu,urlu,mailu,passwu,descu)
    except Exception:
        print("Ошибка выгрузки")
        pass
    

@eel.expose
def beackup():
    try:
        wb = load_workbook('./beackdata.xlsx')
        sheet = wb['Sheet1']
        namecl11 = sheet['B2'].value
        city11= sheet['B3'].value
        cityr11= sheet['B4'].value
        ciadress11= sheet['B5'].value
        street11= sheet['B6'].value
        home11= sheet['B7'].value
        adress11= sheet['B8'].value
        numclinic11= sheet['B9'].value
        ind11= sheet['B10'].value
        fio11= sheet['B11'].value
        timework11= sheet['B12'].value
        url11= sheet['B13'].value
        mail11= sheet['B14'].value
        keysl11= sheet['B15'].value
        passw11= sheet['B16'].value
        desc11= sheet['B17'].value
        tupecl11= sheet['B18'].value
        eel.beackupsh(namecl11, city11, cityr11,ciadress11,street11, home11, adress11,numclinic11,ind11,fio11,timework11,url11,mail11,keysl11,passw11,desc11,tupecl11)
        return 0
    
    except Exception:
        print("Ошибка выгрузки")
        pass
    
@eel.expose
def logg(m):
    global loginn
    mmail=m.split("@")
    if "yandex" in mmail[1] or "gmail" in mmail[1] or "mail" in mmail[1]:
        loginn="login70"+mmail[0]+str(chi)
        loginn = loginn.replace("_", "")
        loginn = loginn.replace(" ", "")
        loginn = loginn.replace(".", "")
        loginn = loginn.replace("-", "")
    else:
        loginn=mmail[0].replace(".", "-")+"-"+mmail[1].replace(".", "-")
    eel.she(loginn)
    eel.show()
    return loginn

@eel.expose
def conti(cia,status,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind,sites,podd):
    global loginn
    
    wb = load_workbook('./st/b.xlsx')
    sheet = wb['Sheet1']
    qq = sheet['B2'].value
        
    df = pd.DataFrame({'jjj': [qq-1]})
    df.to_excel('./st/b.xlsx')
    
    df = pd.DataFrame({'Данные': [namecl, city, cityr,ciadress,street, home, adress,numclinic,ind,fio,timework,url,mail,keysl,passw,desc,tupecl]})
    df.to_excel('./beackdata.xlsx')
    
    wb = load_workbook('./express-result.xlsx')
    sheet = wb['Sheet1']
    list_B2 = sheet['B1'].value
    print(list_B2)
    print(sites)
    numclinic="8"+numclinic
    numpl="+7"+numpl
    numcodcity=numcodcity[:-7]
    numclshot=numclshot[3:]
    numtrue=numn
        
    if fio.count(" ") == 2:
        fiom=fio.split(" ")
        f=fiom[0]
        i=fiom[1]
        o=fiom[2]
    else:
        f="Дронов"
        i="Михаил"
        o="Иванович"
    if city[:-2] in namecl:
        unamecl="ООО"+" \""+namecl[:-(len(city)+3)]+"\" в "+city
    else:
        unamecl=f"ООО \"{namecl}\" в {city}"
    print(unamecl)
    namepers=i+" "+f
    if mail.count("@") == 1:
        uurl=url[:-4]
        uurl=uurl[8:]
        uurl = uurl.replace(".", "-")
        uurl = uurl.replace("_", "-")
        
        print("Логин(Ник): "+login)
    if namecl !="":
        print("Название: "+namecl)
    else:
        print("Название: !!!")
    if url !="":
        print("Ссылка на сайт: "+url)
    else:
        print("Ссылка на сайт: !!!")
    if len(numclinic)>1:
        print("Номер: "+numclinic[:-10]+"("+numclinic[1:-7]+")"+numclinic[4:-4]+"-"+numclinic[7:-2]+"-"+numclinic[9:])
    else:
        print("Номер: !!!")
    if city !="":
        print("Город, область: "+city+", "+cityr)
    else:
        print("Город, область: !!!")
    if ciadress !="":
        print("Полный адрес: "+ciadress)
    else:
        print("Полный адрес: !!!")
    if adress !="":
        print("Адрес: "+adress)
    else:
        print("Адрес: !!!")
    if street !="":
        print("Улица: "+street)
    else:
        print("Улица: !!!")
    if home !="":
        print("Дом: "+home)
    else:
        print("Дом: !!!")
    print("Пароль: "+passw)
    print("ФИО: "+fio)
    print("Сфера: "+tupecl)
    if tupecl == "":
        tupecl="Клиника наркологической помощи"
    if keysl == "":
        keysl="нарколог на дом, вывод из запоя, лечение от алкоголизма, кодирование от алкоголизма, наркологическая помощь, лечение наркомании"
    if timework == "":
        timework="Круглосуточно, ежедневно"
    if passw == "":
        passw="LW9Tx44dd"
    if ind=="":
        service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
        options = Options()
        options.add_argument("--headless")
        brow1=webdriver.Firefox(service=service,options=options)
        try:
            brow1.get(url="https://www.pochta.ru/RU/post-index")
            sleep(2)
        except Exception:
            pass
        try:
            zz=brow1.find_element(By.XPATH, "/html/body/div[6]/div/div/div[2]/div/div/div/div/div[1]/div/div/div/input")
            zz.click()
            zz.clear()
            zz.send_keys(ciadress)
            sleep(1)
            zz.send_keys(Keys.DOWN)
            sleep(1)
            zz.send_keys(Keys.ENTER)
            sleep(2)
            ind=brow1.find_element(By.CLASS_NAME, "index-card__postal-code").text
        except Exception:
            pass
        brow1.quit()
        
        if ind !="":
            print("Индекс: "+ind+"\n\n")
        else:
            print("Индекс: !!!\n")
    login=logg(mail)
    if "\n" in status:
        statuss=status.split("\n")
        for stat in statuss:
            print(stat[:-1])
            popit(cia,stat,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind,sites,podd)
    else:
        popit(cia,status,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind,sites,podd)

@eel.expose
def updateurl(namecl,city,cityr,ciadress,street,home,adress,numclinic,url,mail,desc,passw,ind):
    conn=sqlite3.connect(f'{os.getcwd()}\\db1.sqlite3')
    cur=conn.cursor()
    cur.execute("UPDATE mass SET name=? ,city=? ,cityr=? ,fulladress=? ,street=? ,home=? ,adress=? ,phone=? ,indexx=? ,url=? ,mail=? ,passw=? ,desc=? WHERE url=? ",(namecl,city,cityr,ciadress,street,home,adress,numclinic,ind,url,mail,passw,desc,url))
    conn.commit()
    cur.close()
    conn.close()
    
@eel.expose
def opsite():
    eel.show("site.html")

def popit(cia,izzi,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind,sites,podd):
    
    conn=sqlite3.connect(f'{os.getcwd()}\\db1.sqlite3')
    cur=conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS mass (id int auto_increment primary key, name varchar(200),
                city varchar(50),cityr varchar(50),fulladress varchar(200),street varchar(100),home varchar(30),
                adress varchar(180),phone varchar(200),indexx varchar(200),url varchar(200), mail varchar(20),passw varchar(100),desc text)''')
    conn.commit()
    cur.execute(f"SELECT * FROM mass")
    mass=cur.fetchall()
    mas_stat=0
    for m in mass:
        if str(m[10])==str(url):
            mas_stat=1
    if mas_stat==0:
        cur.execute("INSERT INTO mass (name,city,cityr,fulladress,street,home,adress,phone,indexx,url,mail,passw,desc) VALUES ('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')" % (namecl,city,cityr,ciadress,street,home,adress,numn,ind,url,mail,passw,desc))
        conn.commit()
    cur.close()
    conn.close()
    
    print("Процесс...")
    eel.goprog()
    izzi=izzi+"\n"
    urr = os.path.abspath('')
    urr=urr.replace("\\", "/")
    urr=str(urr)
    ur=urr
    print(izzi)
    if cii==ci:
        if izzi=="Все\n" or izzi=="все\n" or izzi=="all\n" or izzi=="All\n":
            print("Вызов \"Все\"\n\n")
            zz=1
            service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
            brow=webdriver.Firefox(service=service)
            buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
            brow.install_addon(buster, temporary=True)
            buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
            brow.install_addon(buster2, temporary=True)
            for iz in range(1,60):
                if iz==18 or iz==36 or iz==54 or iz==72 or iz==90 or iz==108 or iz==126:
                    service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
                    brow=webdriver.Firefox(service=service)
                    buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
                    brow.install_addon(buster, temporary=True)
                    buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
                    brow.install_addon(buster2, temporary=True)
                    zz=1
                
                # ===== ИСПРАВЛЕНИЕ: убрал try/except, чтобы скрипт с капчей не пропускался =====
                spec = importlib.util.spec_from_file_location(f"module.q{iz}q", f"{ur}/st/q{iz}q.py")
                foo1 = importlib.util.module_from_spec(spec)
                sys.modules[f"module.q{iz}q"] = foo1
                spec.loader.exec_module(foo1)
                foo1.goo(brow,zz-1,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)
                zz=zz+1
                
        elif izzi=="Отрезок\n" or izzi=="Интервал\n" or izzi=="интервал\n" or izzi=="отрезок\n" or izzi=="отр\n":
            otr1=int(otr1)
            otr2=int(otr2)
            print("Вызов \"Отрезок с "+str(otr1)+" по "+str(otr2)+"\"\n\n")
            service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
            brow=webdriver.Firefox(service=service)
            buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
            brow.install_addon(buster, temporary=True)
            buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
            brow.install_addon(buster2, temporary=True)
            izi=zz=1
            for iz in range(otr1,otr2+1):
                if iz==18 or iz==36 or iz==54 or iz==72 or iz==90 or iz==108 or iz==126:
                    service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
                    brow=webdriver.Firefox(service=service)
                    buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
                    brow.install_addon(buster, temporary=True)
                    buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
                    brow.install_addon(buster2, temporary=True)
                    zz=1
                izi=izi+1
                spec = importlib.util.spec_from_file_location(f"module.q{iz}q", f"{urr}/st/q{iz}q.py")
                foo1 = importlib.util.module_from_spec(spec)
                sys.modules[f"module.q{iz}q"] = foo1
                spec.loader.exec_module(foo1)
                foo1.goo(brow,zz-1,urr,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)
                zz=zz+1
                
        elif izzi=="Кол-во\n" or izzi=="кол-во\n" or izzi=="количество\n" or izzi=="Количество\n":
            otr1=int(otr1)
            print("Вызов \"Количество "+str(otr1)+" шт.""\"\n\n")
            zz=1
            service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
            brow=webdriver.Firefox(service=service)
            buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
            brow.install_addon(buster, temporary=True)
            buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
            brow.install_addon(buster2, temporary=True)
            for iz in range(1,otr1+1):
                if iz==18 or iz==36 or iz==54 or iz==72 or iz==90 or iz==108 or iz==126:
                    service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
                    brow=webdriver.Firefox(service=service)
                    buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
                    brow.install_addon(buster, temporary=True)
                    buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
                    brow.install_addon(buster2, temporary=True)
                    zz=1
                spec = importlib.util.spec_from_file_location(f"module.q{iz}q", f"{urr}/st/q{iz}q.py")
                foo1 = importlib.util.module_from_spec(spec)
                sys.modules[f"module.q{iz}q"] = foo1
                spec.loader.exec_module(foo1)
                foo1.goo(brow,zz,urr,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)
                zz=zz+1
                
        elif izzi=="Определенные сайты\n" or izzi=="Определенные\n" or izzi=="Определенные сайты":
            print("Вызов \"Определенные сайты\"\n\n")
            service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
            brow=webdriver.Firefox(service=service)
            buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
            brow.install_addon(buster, temporary=True)
            buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
            brow.install_addon(buster2, temporary=True)
            izi=zz=1
            for iz in range(1,len(sites)+1):
                if iz==18 or iz==36 or iz==54 or iz==72 or iz==90 or iz==108 or iz==126:
                    service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
                    brow=webdriver.Firefox(service=service)
                    buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
                    brow.install_addon(buster, temporary=True)
                    buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
                    brow.install_addon(buster2, temporary=True)
                    izi=1
                
                spec = importlib.util.spec_from_file_location(f"module.q{sites[zz-1]}q", f"{urr}/st/q{sites[zz-1]}q.py")
                foo1 = importlib.util.module_from_spec(spec)
                sys.modules[f"module.q{iz}q"] = foo1
                spec.loader.exec_module(foo1)
                foo1.goo(brow,izi-1,urr,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)
                zz=zz+1
                izi=izi+1
                
        elif izzi=="Массовая\n":
            print("Вызов \"Массовая\"\n\n")
            podd=podd.split("\n")
            for urlii in podd:
                print(urlii)
                try:
                    conn=sqlite3.connect(f'{os.getcwd()}\\db1.sqlite3')
                    cur=conn.cursor()
                    cur.execute(f"SELECT * FROM mass")
                    mass=cur.fetchall()
                    for m in mass:
                        if str(m[10])==str(urlii):
                            nameu=str(m[1])
                            cityu=str(m[2])
                            cityru=str(m[3])
                            fulladressu=str(m[4])
                            streetu=str(m[5])
                            homeu=str(m[6])
                            adressu=str(m[7])
                            numnu=str(m[8])
                            indexu=str(m[9])
                            urlu=str(m[10])
                            mailu=str(m[11])
                            passwu=str(m[12])
                            descu=str(m[13])
                            break
                    cur.close()
                    conn.close()
                    ssts=1
                    print("1"+nameu)
                    eel.beackupshurl(nameu, cityu, cityru,fulladressu,streetu, homeu, adressu,numnu,indexu,urlu,mailu,passwu,descu)
                    sleep(0.5)
                    eel.getdan()
                except Exception:
                    print("Ошибка выгрузки")
                    pass
                
        elif izzi=="Региональные\n":
            print("Вызов \"Региональные\"\n\n")
            zz=1
            service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
            print(f"-{izzi}-")
            brow=webdriver.Firefox(service=service)
            for iz in range(1,69):
                if iz==18 or iz==36 or iz==54 or iz==72 or iz==90 or iz==108 or iz==126:
                    service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
                    brow=webdriver.Firefox(service=service)
                    zz=1
                
                spec = importlib.util.spec_from_file_location(f"module.q{iz}q", f"{urr}/st/{cia}/q{iz}q.py")
                foo1 = importlib.util.module_from_spec(spec)
                sys.modules[f"module.q{iz}q"] = foo1
                spec.loader.exec_module(foo1)
                foo1.goo(brow,zz,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)
                zz=zz+1
        elif izzi=="Экспресс(beta)\n" or izzi=="Экспрес\n":
            
            sss=[2,4,5,6,9,11,13,16,17,19,21,24]
            print("Вызов \"Экспресс+выгрузка\"\n\n")
            service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
            brow=webdriver.Firefox(service=service)
            izi=zz=1
            b2=111
            ar=[0, 1, 2, 3,4, 5,6,7,8,9,10,11,12,13,14,15,16,17,18]
            for iz in range(1,len(sss)+1):
                if iz==18 or iz==36 or iz==54 or iz==72 or iz==90 or iz==108 or iz==126:
                    service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
                    brow=webdriver.Firefox(service=service)
                    zz=1
                izi=izi+1
                spec = importlib.util.spec_from_file_location(f"module.q{sss[iz-1]}q", f"{urr}/st/autost/q{sss[iz-1]}q.py")
                foo1 = importlib.util.module_from_spec(spec)
                sys.modules[f"module.q{sss[iz-1]}q"] = foo1
                spec.loader.exec_module(foo1)
                b2="Nne"
                foo1.goo(brow,zz-1,urr,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)
                wb = load_workbook('./st/autost/ex/ur.xlsx')
                sheet = wb['Sheet1']
                b2 = sheet['B2'].value
                ar[iz-1]=b2
                print("("+str(ar[iz-1])+") ind: "+str(ar.index(ar[iz-1])))
                zz=zz+1
                print("IND "+str(ar.index(ar[iz-1])))
                print(iz)
                print(b2)
                print(ar[iz-1])
            
            df = pd.DataFrame({
    'Номер': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25],
    'Сайт': [
        "http://otzyvgid.ru/",
"https://spravka.city/",
"https://topserver.ru/",
"https://placesrf.ru/",
"https://yellowpages.vsego.ru/",
"https://blizko.pro/",
"https://orghost.ru/",
"https://promportal.su/",
"https://flado.ru/",
"https://www.orgpage.ru/",
"https://www.opt-union.ru/",
"https://xn--80atjc.xn--p1ai/",
"https://2msk.ru/",
"https://msk24.net/",
"495ru.ru",
"https://catalog-777.com/",
"spravka.me",
"spb24.net",
"damspravku.ru",
"doski.ru",
"https://dbo.ru/",
"https://spravochnik.city/",
"https://1000dosok.ru/",
"https://spravkainform.ru/",
"https://krasotaimedicina.ru/"
    ],
    'Карточка': [ar[0], ar[1], ar[2], ar[3], ar[4], ar[5], ar[6], ar[7], ar[8], ar[9], ar[10], ar[11]],
    'Статус': [
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово",
        "Готово"
    ]
})
            df.to_excel('./express-result.xlsx')
                
def tatabl(uuu):
    print(uuu)

@eel.expose
def addbd(namecl,city,cityr,ciadress,street,home,adress,numn,urll,mail,desc,passw,ind):
    try:
        conn=sqlite3.connect(f'{os.getcwd()}\\db1.sqlite3')
        cur=conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS mass (id int auto_increment primary key, name varchar(200),
                    city varchar(50),cityr varchar(50),fulladress varchar(200),street varchar(100),home varchar(30),
                    adress varchar(180),phone varchar(200),indexx varchar(200),url varchar(200), mail varchar(20),passw varchar(100),desc text)''')
        conn.commit()
        cur.execute(f"SELECT * FROM mass")
        mass=cur.fetchall()
        mas_stat=0
        for m in mass:
            if str(m[10])==str(urll):
                mas_stat=1
        if mas_stat==0:
            cur.execute("INSERT INTO mass (name,city,cityr,fulladress,street,home,adress,phone,indexx,url,mail,passw,desc) VALUES ('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')" % (namecl,city,cityr,ciadress,street,home,adress,numn,ind,urll,mail,passw,desc))
            conn.commit()
        cur.close()
        conn.close()
        print(f"Запись {urll} добавлена!")
    except Exception:
        print(f"ОШИБКА! Запись {urll} не добавлена!")
        pass
    
    
@eel.expose
def getpdan(namecl77,city77,cityr77,ciadress77,street77,home77,adress77,numn77,urll77,mail77,desc77,passw77,ind77,sites):
    urr = os.path.abspath('')
    urr=urr.replace("\\", "/")
    urr=str(urr)
    ur=urr
    namecl=namecl77
    city=city77
    cityr=cityr77
    ciadress=ciadress77
    street=street77
    home=home77
    adress=adress77
    numn=numn77
    urll=urll77
    mail=mail77
    desc=desc77
    passw=passw77
    ind=ind77
    numclinic="8"+numn
    numpl="+7"+numn
    numcodcity=numn[:-7]
    numclshot=numn[3:]
    numtrue=numn
    global loginn
    mmail=mail.split("@")
    if "yandex" in mmail[1] or "gmail" in mmail[1] or "mail" in mmail[1]:
        loginn="login70"+mmail[0]+str(chi)
    else:
        loginn=mmail[0].replace(".", "-")+"-"+mmail[1].replace(".", "-")
    loginn = loginn.replace("_", "")
    loginn = loginn.replace(" ", "")
    loginn = loginn.replace(".", "")
    loginn = loginn.replace("-", "")
    fio="Дронов Михаил Иванович"
    if fio.count(" ") == 2:
        fiom=fio.split(" ")
        f=fiom[0]
        i=fiom[1]
        o=fiom[2]
    else:
        f="Дронов"
        i="Михаил"
        o="Иванович"
    if city[:-2] in namecl:
        unamecl="ООО"+" \""+namecl[:-(len(city)+3)]+"\" в "+city
    else:
        unamecl=f"ООО \"{namecl}\" в {city}"
    print(unamecl)
    namepers=i+" "+f
    print(111)
    service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
    brow=webdriver.Firefox(service=service)
    buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
    brow.install_addon(buster, temporary=True)
    buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
    brow.install_addon(buster2, temporary=True)
    izi=zz=1
    for iz in range(1,len(sites)+1):
        if iz==18 or iz==36 or iz==54 or iz==72 or iz==90 or iz==108 or iz==126:
            service = Service(executable_path=f"{os.getcwd()}\\geckodriver.exe")
            brow=webdriver.Firefox(service=service)
            buster = f"{os.getcwd()}\\buster_captcha_solver-2.0.1.xpi"
            brow.install_addon(buster, temporary=True)
            buster2 = f"{os.getcwd()}\\adblock_plus-3.17.1.xpi"
            brow.install_addon(buster2, temporary=True)
            izi=1  
        spec = importlib.util.spec_from_file_location(f"module.q{sites[zz-1]}q", f"{urr}/st/q{sites[zz-1]}q.py")
        foo1 = importlib.util.module_from_spec(spec)
        sys.modules[f"module.q{iz}q"] = foo1
        spec.loader.exec_module(foo1)
        foo1.goo(brow,izi-1,urr,1,1,urll,"",namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,"Дронов Михаил Иванович",f,i,o,"Круглосуточно, ежедневно",urll,mail,"нарколог на дом, вывод из запоя, лечение от алкоголизма, кодирование от алкоголизма, наркологическая помощь, лечение наркомании",desc,"Клиника наркологической помощи",passw,loginn,numcodcity,numclshot,numn,numpl,"","","","",ind)
        zz=zz+1
        izi=izi+1

eel.start("index.html", size=(710,750),port="8080")