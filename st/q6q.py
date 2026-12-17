import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests

def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    br=brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)

def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    wwww=notwww.split("\n")
    for q in wwww:
        if "blizko" in q or "6" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w=f"https://blizko.pro/add"
    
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
    
    # 1. Выбор региона и области
    try:
        brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[1]/div/select/option[4]").click()
        sleep(1)
        
        try:
            brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[2]/div/select/option[contains(text(),'{cityr}')]").click()
        except:
            try:
                brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[2]/div/select/option[contains(text(),'Воронежская область')]").click()
            except:
                print("Ошибка: выбор области /blizko.pro")
                return 0
        sleep(1)
    except Exception:
        print("Ошибка: выбор региона/области /blizko.pro")
        return 0
    
    # 2. Выбор города
    try:
        sleep(2)
        city_found = False
        
        try:
            brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[3]/div/select/option[contains(text(),'{city}')]").click()
            city_found = True
            print(f"Город '{city}' найден по точному совпадению")
        except:
            pass
        
        if not city_found:
            try:
                city_options = brow.find_elements(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[3]/div/select/option")
                for option in city_options[1:]:
                    if city.lower() in option.text.lower():
                        option.click()
                        city_found = True
                        print(f"Город '{city}' найден как '{option.text}'")
                        break
            except:
                pass
        
        if not city_found:
            try:
                brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[3]/div/select/option[contains(text(),'Воронеж')]").click()
                print("Выбран резервный город: Воронеж")
                city_found = True
            except:
                pass
        
        if not city_found:
            print(f"Ошибка: город '{city}' не найден /blizko.pro")
            return 0
            
        sleep(1)
    except Exception as e:
        print(f"Ошибка выбора города: {e}")
        return 0
    
    # 3. Улица
    try:
        street_input = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[1]/div/input[2]")
        street_input.clear()
        street_input.send_keys(street)
        sleep(1)
        
        try:
            brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[1]/div/ul/li[1]").click()
        except:
            try:
                brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[1]/div/ul/li").click()
            except:
                pass
    except Exception:
        print("Ошибка: улица /blizko.pro")
        pass
    
    # 4. Номер дома
    try:
        home_input = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/input[1]")
        home_input.clear()
        home_input.send_keys(home)
        sleep(1)
        
        try:
            brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li[1]").click()
        except:
            try:
                brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
            except:
                pass
    except Exception:
        print("Ошибка: номер дома /blizko.pro")
        pass
    
    # 5. Название компании
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[4]/div[1]/input")
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: название компании /blizko.pro")
        pass
    
    # 6. Краткое описание
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[4]/div[2]/input")
        zz.clear()
        zz.send_keys(tupecl)
    except Exception:
        print("Ошибка: краткое описание /blizko.pro")
        pass
    
    # 7. Полное название
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[4]/div[3]/input")
        zz.clear()
        zz.send_keys(unamecl)
    except Exception:
        print("Ошибка: полное название /blizko.pro")
        pass
    
    # 8. Категория
    try:
        brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[5]/div[2]/div[1]/div/select/option[5]").click()
        sleep(1)
        brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[5]/div[2]/div[2]/div/div/select/option[4]").click()
        sleep(0.5)
        brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[5]/div[2]/div[3]/div/span").click()
    except Exception:
        print("Ошибка: категория /blizko.pro")
        pass
    
    # 9. Описание
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[6]/div/textarea")
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: описание /blizko.pro")
        pass
    
    # 10. Ключевые слова
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[7]/div/span[2]/span[1]/span/span/textarea")
        zz.clear()
        zz.send_keys(keysl)
    except Exception:
        print("Ошибка: ключевые слова /blizko.pro")
        pass
    
    # 11. ГРАФИК РАБОТЫ
    try:
        zz = brow.find_element(By.XPATH, "//*[@id='input-form']/div/div[1]/div/div[9]/div[1]/div[1]/div/div/div[1]/input[1]")
        zz.clear()
        zz.send_keys("00:00")
        zz = brow.find_element(By.XPATH, "//*[@id='input-form']/div/div[1]/div/div[9]/div[1]/div[1]/div/div/div[1]/input[2]")
        zz.clear()
        zz.send_keys("00:00")
        zz = brow.find_element(By.XPATH, "//*[@id='input-form']/div/div[1]/div/div[9]/div[1]/div[2]/div/div/div[1]/input[1]")
        zz.clear()
        zz.send_keys("00:00")
        zz = brow.find_element(By.XPATH, "//*[@id='input-form']/div/div[1]/div/div[9]/div[1]/div[2]/div/div/div[1]/input[2]")
        zz.clear()
        zz.send_keys("00:00")
        print("График работы заполнен")
    except Exception:
        print("Ошибка: график работы /blizko.pro")
        pass
    
    # 12. Телефон
    try:
        zz = brow.find_element(By.XPATH, "//*[@id='firms-phones-0']")
        zz.clear()
        zz.send_keys(numclinic)
    except Exception:
        print("Ошибка: телефон /blizko.pro")
        pass
    
    # 13. Email
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[12]/div[2]/div[1]/table/tbody/tr/td[1]/div/input")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email /blizko.pro")
        pass
    
    # 14. Сайт
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[12]/div[3]/div[1]/table/tbody/tr/td[1]/div/input")
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: сайт /blizko.pro")
        pass
    
    # 15. Email для регистрации
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[17]/input")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: email для регистрации /blizko.pro")
        pass
    
    # 16. Пароль
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[18]/input")
        zz.clear()
        zz.send_keys(passw)
    except Exception:
        print("Ошибка: пароль /blizko.pro")
        pass
    
    # 17. Подтверждение пароля
    try:
        zz = brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[19]/input")
        zz.clear()
        zz.send_keys(passw)
    except Exception:
        print("Ошибка: подтверждение пароля /blizko.pro")
        pass
    
    # 18. Согласие с правилами
    try:
        brow.find_element(By.XPATH, "/html/body/div[3]/div/div[1]/p").click()
        sleep(0.2)
        brow.find_element(By.XPATH, "//*[@id='user-consider']").click()
    except Exception:
        print("Ошибка: правила /blizko.pro")
        pass
    
    sleep(2)
    print("Готово")
    return 1

# import array as arr
# from time import sleep
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# import requests
# def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
#     br=brow
#     brow.execute_script("window.open('');")
#     brow.switch_to.window(brow.window_handles[z])
#     ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)
# def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
#     def solve_captcha(api_key, site_key, url):
#         url = f"http://2captcha.com/in.php?key={api_key}&method=userrecaptcha&googlekey={site_key}&pageurl={url}&json=1"
#         resp = requests.get(url)
#         request_id = resp.json()['request']
#         captcha_result = None
#         while not captcha_result:
#             resp = requests.get(f"http://2captcha.com/res.php?key={api_key}&action=get&id={request_id}&json=1")
#             if resp.json()['status'] == 1:
#                 captcha_result = resp.json()['request']
#             elif resp.json()['status'] == 0:
#                 sleep(5)
#         return captcha_result
#     wwww=notwww.split("\n")
#     cit=city
#     for q in wwww:
#         if "mediapure.ru" in q or "82" in q:
#             w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
#             return 0
#         else:
#             w=f"https://blizko.pro/add"
#     brow.get(url=w)
#     sleep(3)
# #     sitekey = brow.execute_script("""
# #     return window._cf_chl_opt.chlApiSitekey;
# # """)
# #     API_KEY = '8d0a5d315cd9c08befb666adc506a903'
# # # Замените на URL, где появляется капча Cloudflare Turnstile

# #     captcha_response=solve_captcha(API_KEY, sitekey, w)
# #     sleep(10)
# #     brow.execute_script(f"document.getElementById('g-recaptcha-response').innerHTML='{captcha_response}';")
#     v=0
#     try:
#         brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[1]/div/select/option[4]").click()
#         sleep(1)
#         brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[2]/div/select/option[contains(text(),'{cityr}')]").click()
#         sleep(0.5)
#     except Exception:
#         try:
#             sleep(0.8)
#             brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[2]/div/select/option[contains(text(),'Воронежская область')]").click()
#             v=1
#             sleep(0.5)
#         except Exception:
#             print("Ошибка: xp /blizko.pro")
#             pass
#         pass
#     try:
#         sleep(1)
#         brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[3]/div/select/option[contains(text(),'{city}')]").click()
#         sleep(0.5)
#     except Exception:
#         try:
#             sleep(0.8)
#             brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[1]/div[3]/div/select/option[contains(text(),'Воронеж')]").click()
#             v=1
#             sleep(0.5)
#         except Exception:
#             print("Ошибка: xp /blizko.pro")
#             pass
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[1]/div/input[2]")
#         zz.clear()
#         zz.send_keys("Ленина")
#         sleep(1)
#         if v==1:
#             sleep(0.8)
#             brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[1]/div/ul/li[4]").click()
#         else:
#             sleep(0.8)
#             brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[1]/div/ul/li").click()
#             v=2

#     except Exception:
#         print("Ошибка: street /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/input[1]")
#         zz.clear()
#         zz.send_keys("1")
#         sleep(1)
#         if v==1:
#             sleep(0.8)
#             brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#         elif v==2:
#             try:
#                 sleep(1)
#                 brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#             except Exception:
#                 try:
#                     zz.clear()
#                     zz.send_keys("2")
#                     sleep(1)
#                     brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                 except Exception:
#                     try:
#                         zz.clear()
#                         zz.send_keys("3")
#                         sleep(1)
#                         brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                     except Exception:
#                         try:
#                             zz.clear()
#                             zz.send_keys("4")
#                             sleep(1)
#                             brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                         except Exception:
#                             try:
#                                 zz.clear()
#                                 zz.send_keys("5")
#                                 sleep(1)
#                                 brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                             except Exception:
#                                 try:
#                                     zz.clear()
#                                     zz.send_keys("6")
#                                     sleep(1)
#                                     brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                                 except Exception:
#                                     try:
#                                         zz.clear()
#                                         zz.send_keys("7")
#                                         sleep(1)
#                                         brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                                     except Exception:
#                                         try:
#                                             zz.clear()
#                                             zz.send_keys("8")
#                                             sleep(1)
#                                             brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                                         except Exception:
#                                             try:
#                                                 zz.clear()
#                                                 zz.send_keys("9")
#                                                 sleep(1)
#                                                 brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[2]/div[2]/div/ul/li").click()
#                                             except Exception:
#                                                 pass
#                                             pass
#                                         pass
#                                     pass
#                                 pass
#                             pass
#                         pass
#                     pass
#                 pass
        
#     except Exception:
#         print("Ошибка: home /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[4]/div[1]/input")
#         zz.clear()
#         zz.send_keys(namecl)
#     except Exception:
#         print("Ошибка: namecl /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[4]/div[2]/input")
#         zz.clear()
#         zz.send_keys(tupecl)
#     except Exception:
#         print("Ошибка: tupecl /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[4]/div[3]/input")
#         zz.clear()
#         zz.send_keys(unamecl)
#     except Exception:
#         print("Ошибка: unamecl /blizko.pro")
#         pass
#     try:
#         brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[5]/div[2]/div[1]/div/select/option[5]").click()
#         sleep(1)
#         brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[5]/div[2]/div[2]/div/div/select/option[4]").click()
#         sleep(0.5)
#         brow.find_element(By.XPATH, f"/html/body/div[3]/div[1]/form/div/div[1]/div/div[5]/div[2]/div[3]/div/span").click()
#     except Exception:
#         print("Ошибка: категория /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[6]/div/textarea")
#         zz.clear()
#         zz.send_keys(desc)
#     except Exception:
#         print("Ошибка: desc /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[7]/div/span[2]/span[1]/span/span/textarea")
#         zz.clear()
#         zz.send_keys(keysl)
#     except Exception:
#         print("Ошибка: keysl /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[9]/div[1]/div[1]/div/div/div[1]/input[1]")
#         zz.clear()
#         zz.send_keys("23:59")
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[9]/div[1]/div[1]/div/div/div[1]/input[2]")
#         zz.clear()
#         zz.send_keys("00:00")
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[9]/div[1]/div[2]/div/div/div[1]/input[1]")
#         zz.clear()
#         zz.send_keys("23:59")
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[9]/div[1]/div[2]/div/div/div[1]/input[2]")
#         zz.clear()
#         zz.send_keys("00:00")
#     except Exception:
#         print("Ошибка: timework /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[12]/div[1]/div[1]/table/tbody/tr/td[1]/div/input")
#         zz.clear()
#         zz.send_keys(numclinic)
#     except Exception:
#         print("Ошибка: numclinic /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[12]/div[2]/div[1]/table/tbody/tr/td[1]/div/input")
#         zz.clear()
#         zz.send_keys(mail)
#     except Exception:
#         print("Ошибка: mail1 /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[12]/div[3]/div[1]/table/tbody/tr/td[1]/div/input")
#         zz.clear()
#         zz.send_keys(url)
#     except Exception:
#         print("Ошибка: url /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[17]/input")
#         zz.clear()
#         zz.send_keys(mail)
#     except Exception:
#         print("Ошибка: mail2 /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[18]/input")
#         zz.clear()
#         zz.send_keys(passw)
#     except Exception:
#         print("Ошибка: passw1 /blizko.pro")
#         pass
#     try:
#         zz=brow.find_element(By.XPATH, "/html/body/div[3]/div[1]/form/div/div[1]/div/div[19]/input")
#         zz.clear()
#         zz.send_keys(passw)
#     except Exception:
#         print("Ошибка: passw2 /blizko.pro")
#         pass
#     try:
#         brow.find_element(By.XPATH, f"/html/body/div[3]/div/div[1]/p").click()
#         sleep(0.2)
#         brow.find_element(By.XPATH, f"//*[@id=\"user-consider\"]").click()
#     except Exception:
#         print("Ошибка: правила /blizko.pro")
#         pass
    
    