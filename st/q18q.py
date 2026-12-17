import array as arr
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import base64
import io
import requests

def goo(brow,z,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    br=brow
    brow.execute_script("window.open('');")
    brow.switch_to.window(brow.window_handles[z])
    ct1(br,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind)

def ct1(brow,ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind):
    wwww=notwww.split("\n")
    cit=city
    uuu = None
    
    for q in wwww:
        if "centr.bizspravka.org" in q or "18" in q:
            w="https://mediapure.ru/wp-content/uploads/2017/12/error-1021x580.jpg"
            return 0
        else:
            w=f"https://centr.bizspravka.org/add/firm"
    
    brow.get(url=w)
    sleep(3)
    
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
        if "Камчатский край" in cityr or "Амурская область" in cityr or "Хабаровский край" in cityr or "Приморский край" in cityr or "Республика Саха" in cityr or "Сахалинская область" in cityr:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[2]").click()
        elif "Марий Эл" in cityr or "Приволжский федеральный округ" in cityr or "Чувашская" in cityr or "Удмуртская" in cityr or "Татарстан" in cityr or "Кировская область" in cityr  or "Самарская область" in cityr  or "Башкортостан" in cityr or "Нижегородская область" in cityr or "Мордовия" in cityr or "Саратовская область" in cityr or "Пензенская область" in cityr or "Оренбургская область" in cityr or "Ульяновская область" in cityr:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[3]").click()
        elif "Архангельская область" in cityr or "Калининградская область" in cityr or "Псковская область" in cityr or "Новгородская область" in cityr or "Коми" in cityr or "Карелия" in cityr or "Вологодская область" in cityr or "Ленинградская область" in cityr or "Мурманская область" in cityr:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[4]").click()
        elif "Северная Осетия" in cityr or "Дагестан" in cityr or "Ингушетия" in cityr or "Кабардино-Балкарская" in cityr:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[5]").click()
        elif "Томская область" in cityr or "Хакасия" in cityr or "Красноярский край" in cityr or "Алтайский край" in cityr or "Новосибирская область" in cityr or "Иркутская область" in cityr or "Забайкальский край" in cityr or "Алтай" in cityr or "Кемеровская область" in cityr or "Омская область" in cityr or "Бурятия" in cityr:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[6]").click()
        elif "Ямало-Ненецкий автономный округ" in cityr or "Свердловская область" in cityr or "Уральский федеральный округ" in cityr or "Челябинская область" in cityr or "Пермский край" in cityr or "Курганская область" in cityr or "Тюменская область" in cityr or "ХМАО" in cityr:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[7]").click()
        elif "Белгородская область" in cityr or "Московская область" in cityr or "Брянская область" in cityr or "Ивановская область" in cityr or "Калужская область" in cityr or "Ярославская область" in cityr or "Владимирская область" in cityr or "Рязанская область" in cityr or "Воронежская область" in cityr or "Тульская область" in cityr or "Костромская область" in cityr or "Тамбовская область" in cityr or "Орловская область" in cityr or "Смоленская область" in cityr or "Липецкая область" in cityr or "Тверская область" in cityr or "Курская область" in cityr:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[8]").click()
        else:
            brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[3]/div[1]/select[1]/option[9]").click()
        
        brow.find_element(By.XPATH, f"/html/body/section/form/fieldset[3]/div[3]/div[1]/select[2]/option[contains(text(),'{cityr}')]").click()
        brow.find_element(By.XPATH, f"/html/body/section/form/fieldset[3]/div[3]/div[1]/select[3]/option[contains(text(),'{city}')]").click()
    except Exception:
        print("Ошибка: xp /centr.bizspravka.org")
        pass
    
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[1]/div[2]/div/input")
        zz.clear()
        zz.send_keys(i)
    except Exception:
        print("Ошибка: i /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[1]/div[3]/div[1]/input")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[2]/div[2]/div/input")
        zz.clear()
        zz.send_keys(namecl)
    except Exception:
        print("Ошибка: namecl /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[2]/div[3]/div[1]/input")
        zz.clear()
        zz.send_keys(tupecl)
    except Exception:
        print("Ошибка: tupecl /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[2]/div[4]/textarea")
        zz.clear()
        zz.send_keys(desc)
    except Exception:
        print("Ошибка: desc /centr.bizspravka.org")
        pass
    try:
        brow.find_element(By.XPATH, "/html/body/section/form/fieldset[2]/div[6]/select/option[390]").click()
    except Exception:
        print("Ошибка: категории /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[2]/div[8]/div/div[1]/div")
        zz.click()
        zz.send_keys(keysl)
        zz.send_keys(Keys.ENTER)
    except Exception:
        print("Ошибка: keysl /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[2]/div/input")
        zz.clear()
        zz.send_keys(ind)
    except Exception:
        print("Ошибка: ind /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[5]/div/input")
        zz.clear()
        zz.send_keys(street)
    except Exception:
        print("Ошибка: street /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[3]/div[6]/div/input")
        zz.clear()
        zz.send_keys(home)
    except Exception:
        print("Ошибка: home /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[4]/div[2]/div/input")
        zz.clear()
        zz.send_keys(numclinic)
    except Exception:
        print("Ошибка: numclinic /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[4]/div[4]/div/input")
        zz.clear()
        zz.send_keys(mail)
    except Exception:
        print("Ошибка: mail /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[4]/div[5]/div/input")
        zz.clear()
        zz.send_keys(url)
    except Exception:
        print("Ошибка: url /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/fieldset[5]/div[2]/div/input")
        zz.clear()
        zz.send_keys(unamecl)
    except Exception:
        print("Ошибка: unamecl /centr.bizspravka.org")
        pass
    try:
        zz=brow.find_element(By.XPATH, "/html/body/section/form/div/input[2]")
        zz.clear()
        zz.send_keys("2")
    except Exception:
        print("Ошибка: капча /centr.bizspravka.org")
        pass
    
    sleep(2)
    
    # Ожидание кликабельности кнопки отправки
    try:
        WebDriverWait(brow, 10).until(
            EC.element_to_be_clickable((By.XPATH, "/html/body/section/form/div/input[3]"))
        ).click()
        print("✅ Форма отправлена")
    except Exception as e:
        print(f"Ошибка отправки: {e}")
        pass
    
    print("Готово")
    
#     API_KEY="8d0a5d315cd9c08befb666adc506a903"
#     solver = TwoCaptcha('8d0a5d315cd9c08befb666adc506a903')
#     # captcha_page_url = "https://recaptcha-demo.appspot.com/recaptcha-v2-checkbox.php"
#     # brow1=brow
#     brow.find_element(By.XPATH, "/html/body/footer/section/div[1]/img").click()
#     brow.find_element(By.XPATH, "/html/body/section/form/div/div/div/div/iframe").click()
#     iframe = brow.find_element(By.XPATH, '/html/body/section/form/div/div/div/div/iframe')
#     brow.switch_to.frame(iframe)
    
#     # brow.find_element(By.XPATH, '//*[@id="rc-anchor-container"]').click()
    
#     sleep(3)
#     site_key = brow.find_element(By.XPATH, '/html/body/section/form/div/div').get_attribute('data-sitekey')
    
#     response = requests.post(
#     'http://2captcha.com/in.php',
#     data={
#         'key': API_KEY,
#         'method': 'userrecaptcha',
#         'googlekey': site_key,
#         'pageurl': url,
#         'json': 1
#     }
# )
#     request_id = response.json()['request']

#     # Получаем ответ на капчу через 2captcha.com
#     while True:
#         sleep(5)  # Ждем 5 секунд, прежде чем проверить статус решения капчи
#         response = requests.get(
#             f'http://2captcha.com/res.php?key={API_KEY}&action=get&id={request_id}&json=1'
#         )
#         if response.json()['status'] == 1:
#             captcha_response = response.json()['request']
#             break

#     # Вводим ответ на капчу на странице
#     brow.execute_script(f'document.getElementById("g-recaptcha-response").innerHTML="{captcha_response}";')
    
    
    
    # response = solver.recaptcha(sitekey='SITE_KEY', url=w)
    # code = response['code']
    # print(f"Successfully solved the Captcha. The solve code is {code}")
    # recaptcha_response_element = brow.find_element(By.ID, 'g-recaptcha-response')
    # brow.execute_script(f'arguments[0].value = "{code}";', recaptcha_response_element)

    # # Submit the form
    # submit_btn = brow.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    # submit_btn.click()
    
    
#     brow.find_element(By.XPATH, "/html/body/section/form/div/div/div/div/iframe").click()
#     sleep(5)
#     # image = brow.find_element(By.XPATH, "/html/body/div[4]/div[4]/iframe").screenshot_as_png
#     # imageStream = io.BytesIO(image)
#     # im = Image.open(imageStream)
#     # im.save(image_path)
    
#     button_element = brow.find_element(By.XPATH, "/html/body/div[4]/div[4]/iframe")
    
#     with open("element.jpg", "wb") as elem_file:
#         elem_file.write(button_element.screenshot_as_png)
#     sleep(0.5)
#     im = Image.open('element.jpg')
#     im_crop = im.crop((8, 128, 392, 513))
#     rgb_im = im_crop.convert('RGB')
#     rgb_im.save('element1.jpg', quality=95)
#     sleep(0.5)
#     # brow.save_screenshot('screenie.png')
    
    
#     api_key = '53082f652a763aa1ef8c5b79c0e85f6f'
    
#     def solve_captcha(api_key, image_path):
#     # Прочитайте изображение и преобразуйте его в base64
#         with open(image_path, 'rb') as img_file:
#             image_base64 = base64.b64encode(img_file.read()).decode('utf-8')
#         imginstructions = "move|123,456|click|789,1011|wait|2000|click|1213,1415"
#         # Отправьте изображение на разгадывание
#         data = {
#             'key': api_key,
#             'body': image_base64,
#             'imginstructions': image_base64,
#             'json': 0,
#         }
        
#         response = requests.post('http://api.white-captcha.com/in.php', json=data, headers={'Content-type': 'application/json'})
#         print(response.text)
        
#         # Получите ID задачи разгадывания
#         response_parts = response.text.split('|')
#         if response_parts[0] == 'OK':
#             task_id = response_parts[1]
            
#             # Подождите некоторое время для завершения разгадывания
#             sleep(30)  # Подождите примерно 30 секунд, но это может варьироваться
            
#             # Запросите результат разгадывания
#             response = requests.get(f"http://api.white-captcha.com/res.php?id={task_id}&json=0&get_coordinates=string")
#             print(response.text)
#         else:
#             print("Ошибка при отправке задачи на разгадывание капчи")
#             zz=brow.find_element(By.XPATH, "//*[@id=\"recaptcha-token\"]")
#             zz.clear()
#             zz.send_keys(response.text)
            

# # Замените 'image_to_solve.jpg' на путь к изображению капчи, которую вы хотите разгадать
#     solve_captcha(api_key, 'element1.jpg')
    # iframe=brow.find_element(By.XPATH, "/html/body/div[4]/div[4]/iframe")
    # element_html = iframe.get_attribute('outerHTML')
    # print(element_html)
    # WebDriverWait(brow, 20).until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, '/html/body/div[4]/div[4]/iframe')))
    # img = WebDriverWait(brow, 20).until(EC.presence_of_element_located((By.XPATH, '#/html/body/div/div/div[2]/div[2]/div/table/tbody/tr[1]/td[1]/div/div[1]/img')))
    # src = img.get_attribute('src')
    # print(element_html)
    
    
    
    # urllib.request.urlretrieve(src, "captcha.jpeg")
    
    # captcha_image_element = brow.find_element(By.XPATH, "//img[@class='rc-image-tile-44']")
    # captcha_image_url = captcha_image_element.get_attribute('src')
    # response = requests.get(captcha_image_url)
    
    
    # if response.status_code == 200:
    #     with open('captcha_image.png', 'wb') as file:
    #         file.write(response.content)
    #     print('Изображение капчи сохранено в captcha_image.png')
    # else:
    #     print('Не удалось загрузить изображение капчи')
    
    
    
    