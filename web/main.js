function beackup(){eel.beackup();}
function beackupurl(){
    urll=document.getElementById('urll').value;
    eel.beackupurl(urll);
}
sss=0
ot1=0
ot2=0

function tableedit(){
    listt=document.getElementById('listtb').value;
    eel.tableedit(listt);
}

eel.expose(getdan);
function getdan(){
    var namecl = document.getElementById('namecl').value;
    var city = document.getElementById('city').value;
    var numn = document.getElementById('numn').value;
    var cityr = document.getElementById('cityr').value;
    var ciadress = document.getElementById('ciadress').value;
    var street = document.getElementById('street').value;
    var mail = document.getElementById('mail').value;
    var home = document.getElementById('home').value;
    var adress = document.getElementById('adress').value;
    var desc = document.getElementById('desc').value;
    var passw = document.getElementById('passw').value;
    var urll = document.getElementById('urll').value;
    urll=document.getElementById('urll').value;
    var ind = document.getElementById('ind').value;
    var sites1=[];
        if (ch1.checked) {sites1.push($("#ch1").val());}
        if (ch2.checked) {sites1.push($("#ch2").val());}
        if(ch3.checked) {sites1.push($("#ch3").val());}
        if(ch4.checked) {sites1.push($("#ch4").val());}
        if(ch5.checked) {sites1.push($("#ch5").val());}
        if(ch6.checked) {sites1.push($("#ch6").val());}
        if(ch7.checked) {sites1.push($("#ch7").val());}
        if(ch8.checked) {sites1.push($("#ch8").val());}
        if(ch9.checked) {sites1.push($("#ch9").val());}
        if(ch10.checked) {sites1.push($("#ch10").val());}
        if(ch11.checked) {sites1.push($("#ch11").val());}
        if(ch12.checked) {sites1.push($("#ch12").val());}
        if(ch13.checked) {sites1.push($("#ch13").val());}
        if(ch14.checked) {sites1.push($("#ch14").val());}
        if(ch15.checked) {sites1.push($("#ch15").val());}
        if(ch16.checked) {sites1.push($("#ch16").val());}
        if(ch17.checked) {sites1.push($("#ch17").val());}
        if(ch18.checked) {sites1.push($("#ch18").val());}
        if(ch19.checked) {sites1.push($("#ch19").val());}
        if(ch20.checked) {sites1.push($("#ch20").val());}
        if(ch21.checked) {sites1.push($("#ch21").val());}
        if(ch22.checked) {sites1.push($("#ch22").val());}
        if(ch23.checked) {sites1.push($("#ch23").val());}
        if(ch24.checked) {sites1.push($("#ch24").val());}
        if(ch25.checked) {sites1.push($("#ch25").val());}
        if(ch26.checked) {sites1.push($("#ch26").val());}
        if(ch27.checked) {sites1.push($("#ch27").val());}
        if(ch28.checked) {sites1.push($("#ch28").val());}
        if(ch29.checked) {sites1.push($("#ch29").val());}
        if(ch30.checked) {sites1.push($("#ch30").val());}
        if(ch31.checked) {sites1.push($("#ch31").val());}
        if(ch32.checked) {sites1.push($("#ch32").val());}
        if(ch33.checked) {sites1.push($("#ch33").val());}
        if(ch34.checked) {sites1.push($("#ch34").val());}
        if(ch35.checked) {sites1.push($("#ch35").val());}
        if(ch36.checked) {sites1.push($("#ch36").val());}
        if(ch37.checked) {sites1.push($("#ch37").val());}
        if(ch38.checked) {sites1.push($("#ch38").val());}
        if(ch39.checked) {sites1.push($("#ch39").val());}
        if(ch40.checked) {sites1.push($("#ch40").val());}
        if(ch41.checked) {sites1.push($("#ch41").val());}
        if(ch42.checked) {sites1.push($("#ch42").val());}
        if(ch43.checked) {sites1.push($("#ch43").val());}
        if(ch44.checked) {sites1.push($("#ch44").val());}
        if(ch45.checked) {sites1.push($("#ch45").val());}
        if(ch46.checked) {sites1.push($("#ch46").val());}
        if(ch47.checked) {sites1.push($("#ch47").val());}
        if(ch48.checked) {sites1.push($("#ch48").val());}
        if(ch49.checked) {sites1.push($("#ch49").val());}
        if(ch50.checked) {sites1.push($("#ch50").val());}
        // if(ch51.checked) {sites1.push($("#ch51").val());}
        // if(ch52.checked) {sites1.push($("#ch52").val());}
        // if(ch53.checked) {sites1.push($("#ch53").val());}
        // if(ch54.checked) {sites1.push($("#ch54").val());}
        // if(ch55.checked) {sites1.push($("#ch55").val());}
        // if(ch56.checked) {sites1.push($("#ch56").val());}
        // if(ch57.checked) {sites1.push($("#ch57").val());}
        // if(ch58.checked) {sites1.push($("#ch58").val());}
        // if(ch59.checked) {sites1.push($("#ch59").val());}
        // if(ch60.checked) {sites1.push($("#ch60").val());}
        // if(ch61.checked) {sites1.push($("#ch61").val());}
    // var ddann = new Object();
    // ddann['namecl'] =namecl;
    // ddann['numn'] =numn;
    // ddann['city'] =city;
    // ddann['cityr'] =cityr;
    // ddann['ciadress'] =ciadress;
    // ddann['mail'] =mail;
    // ddann['street'] =street;
    // ddann['home'] =home;
    // ddann['adress'] =adress;
    // ddann['desc'] =desc;
    // ddann['passw'] =passw;
    // ddann['urll'] =urll;
    // ddann['ind'] =ind;
    // return ddann;
    console.log(city);
    eel.getpdan(namecl,city,cityr,ciadress,street,home,adress,numn,urll,mail,desc,passw,ind,sites1);
}
function addbd(){
    var namecl = document.getElementById('namecl').value;
    var city = document.getElementById('city').value;
    var numn = document.getElementById('numn').value;
    var cityr = document.getElementById('cityr').value;
    var ciadress = document.getElementById('ciadress').value;
    var street = document.getElementById('street').value;
    var mail = document.getElementById('mail').value;
    var home = document.getElementById('home').value;
    var adress = document.getElementById('adress').value;
    var desc = document.getElementById('desc').value;
    var passw = document.getElementById('passw').value;
    var urll = document.getElementById('urll').value;
    urll=document.getElementById('urll').value;
    var ind = document.getElementById('ind').value;
    eel.addbd(namecl,city,cityr,ciadress,street,home,adress,numn,urll,mail,desc,passw,ind);
}
function beackupurl2(){
    urll=document.getElementById('urll').value;
    eel.beackupurl2(urll);
}
  function updateurl(){
    var namecl = document.getElementById('namecl').value;
    var city = document.getElementById('city').value;
    var numn = document.getElementById('numn').value;
    var cityr = document.getElementById('cityr').value;
    var ciadress = document.getElementById('ciadress').value;
    var street = document.getElementById('street').value;
    var mail = document.getElementById('mail').value;
    var home = document.getElementById('home').value;
    var adress = document.getElementById('adress').value;
    var desc = document.getElementById('desc').value;
    var passw = document.getElementById('passw').value;
    var urll = document.getElementById('urll').value;
    urll=document.getElementById('urll').value;
    var ind = document.getElementById('ind').value;
    eel.updateurl(namecl,city,cityr,ciadress,street,home,adress,numn,urll,mail,desc,passw,ind);
  }
eel.expose(beackupsh);
function beackupsh(namecl1, city1, cityr1,ciadress1,street1, home1, adress1,numclinic1,ind1,fio1,timework1,url1,mail1,keysl1,passw1,desc1,tupecl1){
    document.getElementById('namecl').value=namecl1;
    document.getElementById('city').value=city1;
    document.getElementById('cityr').value=cityr1;
    document.getElementById('street').value=street1;
    document.getElementById('ciadress').value=ciadress1;
    document.getElementById('home').value=home1;
    document.getElementById('adress').value=adress1;
    document.getElementById('ind').value=ind1;
    document.getElementById('fio').value=fio1;
    document.getElementById('timework').value=timework1;
    document.getElementById('urll').value=url1;
    document.getElementById('mail').value=mail1;
    document.getElementById('keysl').value=keysl1;
    document.getElementById('passw').value=passw1;
    document.getElementById('desc').value=desc1;
    document.getElementById('tupecl').value=tupecl1;
    document.getElementById('numn').value=numclinic1;
    eel.logg(mail1);
        eel.expose(she);
        function she(qqq){
            login=qqq;
        }
}
eel.expose(beackupshurl);
function beackupshurl(nameu, cityu, cityru,fulladressu,streetu, homeu, adressu,numnu,indexu,urlu,mailu,passwu,descu){
    document.getElementById('namecl').value=nameu;
    document.getElementById('city').value=cityu;
    document.getElementById('cityr').value=cityru;
    document.getElementById('street').value=streetu;
    document.getElementById('ciadress').value=fulladressu;
    document.getElementById('home').value=homeu;
    document.getElementById('adress').value=adressu;
    document.getElementById('ind').value=indexu;
    document.getElementById('urll').value=urlu;
    document.getElementById('mail').value=mailu;
    document.getElementById('passw').value=passwu;
    document.getElementById('desc').value=descu;
    document.getElementById('numn').value=numnu;
    eel.logg(mailu);
        eel.expose(she);
        function she(qqq){
            login=qqq;
        }
    console.log(nameu)
// if(ssts==1){
//     var sites1=[];
//         if (ch1.checked) {sites1.push($("#ch1").val());}
//         if (ch2.checked) {sites1.push($("#ch2").val());}
//         if(ch3.checked) {sites1.push($("#ch3").val());}
//         if(ch4.checked) {sites1.push($("#ch4").val());}
//         if(ch5.checked) {sites1.push($("#ch5").val());}
//         if(ch6.checked) {sites1.push($("#ch6").val());}
//         if(ch7.checked) {sites1.push($("#ch7").val());}
//         if(ch8.checked) {sites1.push($("#ch8").val());}
//         if(ch9.checked) {sites1.push($("#ch9").val());}
//         if(ch10.checked) {sites1.push($("#ch10").val());}
//         if(ch11.checked) {sites1.push($("#ch11").val());}
//         if(ch12.checked) {sites1.push($("#ch12").val());}
//         if(ch13.checked) {sites1.push($("#ch13").val());}
//         if(ch14.checked) {sites1.push($("#ch14").val());}
//         if(ch15.checked) {sites1.push($("#ch15").val());}
//         if(ch16.checked) {sites1.push($("#ch16").val());}
//         if(ch17.checked) {sites1.push($("#ch17").val());}
//         if(ch18.checked) {sites1.push($("#ch18").val());}
//         if(ch19.checked) {sites1.push($("#ch19").val());}
//         if(ch20.checked) {sites1.push($("#ch20").val());}
//         if(ch21.checked) {sites1.push($("#ch21").val());}
//         if(ch22.checked) {sites1.push($("#ch22").val());}
//         if(ch23.checked) {sites1.push($("#ch23").val());}
//         if(ch24.checked) {sites1.push($("#ch24").val());}
//         if(ch25.checked) {sites1.push($("#ch25").val());}
//         if(ch26.checked) {sites1.push($("#ch26").val());}
//         if(ch27.checked) {sites1.push($("#ch27").val());}
//         if(ch28.checked) {sites1.push($("#ch28").val());}
//         if(ch29.checked) {sites1.push($("#ch29").val());}
//         if(ch30.checked) {sites1.push($("#ch30").val());}
//         if(ch31.checked) {sites1.push($("#ch31").val());}
//         if(ch32.checked) {sites1.push($("#ch32").val());}
//         if(ch33.checked) {sites1.push($("#ch33").val());}
//         if(ch34.checked) {sites1.push($("#ch34").val());}
//         if(ch35.checked) {sites1.push($("#ch35").val());}
//         if(ch36.checked) {sites1.push($("#ch36").val());}
//         if(ch37.checked) {sites1.push($("#ch37").val());}
//         if(ch38.checked) {sites1.push($("#ch38").val());}
//         if(ch39.checked) {sites1.push($("#ch39").val());}
//         if(ch40.checked) {sites1.push($("#ch40").val());}
//         if(ch41.checked) {sites1.push($("#ch41").val());}
//         if(ch42.checked) {sites1.push($("#ch42").val());}
//         if(ch43.checked) {sites1.push($("#ch43").val());}
//         if(ch44.checked) {sites1.push($("#ch44").val());}
//         if(ch45.checked) {sites1.push($("#ch45").val());}
//         if(ch45.checked) {sites1.push($("#ch46").val());}
//         if(ch45.checked) {sites1.push($("#ch47").val());}
//         if(ch45.checked) {sites1.push($("#ch48").val());}
//         if(ch45.checked) {sites1.push($("#ch49").val());}
//         if(ch45.checked) {sites1.push($("#ch50").val());}
//         if(ch45.checked) {sites1.push($("#ch51").val());}
//         if(ch45.checked) {sites1.push($("#ch52").val());}
//         if(ch45.checked) {sites1.push($("#ch53").val());}
//     eel.getpdan(nameclu,cityu,cityru,fulladressu,streetu,homeu,adressu,numnu,urlu,mailu,descu,passwu,indu,sites1);
// }

}

inf=document.getElementById('pub1');

namesite=[
"1. yp.ru","2. spravka.city","3. topserver.ru","4. prostoboss.com","5. ...xn--p1ai","6. blizko.pro","7. objavka.ru","8. spravkaru.info","9. wikiotzyv.org","10. flado.ru","11. с ВПН - www.orgpage.ru","12. riane.ru","13. БЕЗ ВПН - spravkarf.ru","14. doski.ru","15. 495ru.ru","16. catalog-777.com","17. spravka.me","18. bizspravka.org","19. rydo.ru","20. www.opt-union.ru","21. dbo.ru","22. med-firmika.ru",  "23. doskainfo.ru","24. meddesk.ru","25. ВПН - spb24.net  -  смотри на город","26. ВПН - msk24.net", "27. ВПН - rusmed.ru", "28. ВПН - medfirms.ru", "29. barahla.net", "30. ВПН - дозаполнить - gde.ru","31. big-book-med.ru","32. fis.ru","33. regtorg.ru", "34. yell.ru","35. informru.ru","36. povezlo.su","37. ВПН - orgi.biz","38. old-board.ru","39. spravkaru.info","40. tradedir.ru","41. portaluslug.ru","42. mobisin.ru","43. bb.rusbic.ru","44. narkologicheskie-kliniki.com","45. zoon.ru","46. bizly.ru - сервер временно НЕ алё :)","47. catcompany.ru - сервер временно НЕ алё :)","48. spravochnik.city - сервер временно НЕ алё :)","49. spravkainform.ru - сервер временно НЕ алё :)","50. адреса.рф - сервер временно НЕ алё :)","51. otzyvgid.ru - сервер временно НЕ алё :)",];

serch=document.getElementById('serch');
for(i=1;i<namesite.length+1;i++){
    inf.innerHTML+='<p id="pch'+i+'"><input type="checkbox" id="ch'+i+'" class="chbox" value="'+i+'">'+namesite[i-1]+'</p>';
}

serch.oninput = function() {
    for(i=1;i<namesite.length+1;i++){
        $('#ch'+i).show();$('#pch'+i).show();
        if(!String(namesite[i-1]).includes(String(serch.value))){
            $('#ch'+i).hide();$('#pch'+i).hide();
        }
    }       
};
podddd=document.getElementById('podd');
podddd.oninput = function() {
    podddd=document.getElementById('podd');
    // podddd=document.getElementById('podd');
    podddd=String(podddd.value);
    console.log(podddd);
    podddd=podddd.replaceAll("\n", "");
    podddd=podddd.replaceAll("/h", "/\nh");
    console.log(podddd);
    document.getElementById('podd').value=podddd;
    // document.getElementById('podd').innerHTML = podddd;

}
// login="";
// eel.expose(massurl);
// function massurl(ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind,sites){
// podd.oninput = function() {
//     podd=document.getElementById('podd');
//     podd=podd.value;
//     p=podd.split("\n");
//     for(ii=1;ii<p.length+1;ii++){
//         console.log("p "+p[ii-1]);
//         eel.massurleel(p[ii-1],ur,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,url,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind,sites)
//     }
// }
// }

vib.oninput = function() {
    vib=document.getElementById('vib');
    vib=vib.value
    v=vib.split("\n")
    for(i=1;i<namesite.length+1;i++){
        for(ii=1;ii<v.length+1;ii++){
            // str = str.slice(0, -1); 
            na=namesite[i-1].substring(4);
            console.log("na "+na);
            console.log("v "+v[ii-1]);
            
            if(String(v[ii-1]).includes(String(na))){
                document.getElementById('ch'+i).checked = false;
                // $('#ch'+i).prop('checked', this.checked);
                // $('#ch'+i).hide();$('#pch'+i).hide();
                console.log("tr "+na);
                break
            }
            else{
                document.getElementById('ch'+i).checked = true;
            }

            // if(!String(namesite).includes(String(v[ii-1]))){
            // if(!String(v[ii-1]).includes(String(namesite[i-1].slice(-4, 0)))){
            //     $('#ch'+i).hide();$('#pch'+i).hide();
            // }
    }
    }
};
function gettable(){
    var resr=""
    for(i=1;i<namesite.length+1;i++){
    if (document.getElementById('ch'+i).checked == true){
        resr=resr+String(document.getElementById('pch'+i).textContent)+"\n"
    }
    }console.log(resr);
    //teCo = resr.innerText;
    navigator.clipboard.writeText(resr);
}
/*function selcity(){
    var e = document.getElementById("selcity");
    var value = e.value;
    var status = e.options[e.selectedIndex].text;
    // if(status=="Краснодар"){

    // }
}*/
function typef(){
    var e = document.getElementById("sta");
    var value = e.value;
    var status = e.options[e.selectedIndex].text;
    if(status=="Определенные" || status=="Массовая" || status=="Все"){
        $('#otr1').hide();
        $('#hotr1').hide();
        $('#otr2').hide();
        $('#hotr2').hide();$('#selcity').hide();
    }
    if(status=="Отрезок"){
        $('#otr1').show();
        $('#hotr1').show();
        $('#otr2').show();
        $('#hotr2').show();$('#selcity').hide();
        document.getElementById('hotr1').textContent = 'Начало диапазона';
    }
    if(status=="Количество"){
        $('#otr1').show();
        $('#hotr1').show();
        $('#otr2').hide();
        $('#hotr2').hide();
        $('#selcity').hide();
        document.getElementById('hotr1').textContent = 'Введите количество';
    }
    
    // if(status=="Региональные"){
    //     $('#selcity').show();
    //     $('#otr1').hide();
    //     $('#hotr1').hide();
    //     $('#otr2').hide();
    //     $('#hotr2').hide();
    //     // document.getElementById('hotr1').textContent = 'Введите количество';
    // }
}
$('#selcity').hide();
$('#otr1').hide();
$('#status').hide();
$('#hstatus').hide();
$('#hotr1').hide();
$('#otr2').hide();
$('#hotr2').hide();

function osite(){
    eel.opsite();
}

window.addEventListener("resize", function(){
    window.resizeTo(710, 550);
});

$('.stat').hide();
function ca(status,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numclinic,numtrue,namepers,fio,f,i,o,timework,urll,mail,keysl,desc,tupecl,passw,login,numcodcity,numclshot,numn,numpl,shcir,regi,ob,bb,ind,podd){
    if(status=="Определенные сайты"){
        var status = document.getElementById('status').value;
    }
    console.log(3)
    setTimeout(function() {$('.stat').show();
        // setTimeout(function() {$('.stat').hide();
        //     // setTimeout(function() {$('.stat').show();}, (100));
        //     // setTimeout(function() {$('.stat').hide();}, (200));
        //     // setTimeout(function() {$('.stat').show();}, (300));
        if(document.getElementById('ind').value==""){
            setTimeout(function() {
                document.getElementById('stat').textContent = 'Поиск индекса....';
                setTimeout(function() {document.getElementById('stat').textContent = "Поиск индекса...";document.title = "Поиск индекса...";}, (3000));
                setTimeout(function() {document.getElementById('stat').textContent = "Поиск индекса..";document.title = "Поиск индекса..";}, (6000));
                setTimeout(function() {document.getElementById('stat').textContent = "Поиск инд кса...";document.title = "Поиск инд кса...";}, (8000));
                setTimeout(function() {document.getElementById('stat').textContent = "Поиск индЕкса..";document.title = "Поиск индЕкса..";}, (10000));
                setTimeout(function() {document.getElementById('stat').textContent = "Поиск индекса...";document.title = "Поиск индекса..";}, (12000));
            setTimeout(function() {document.getElementById('stat').textContent = "Процесс...";document.title = "Процесс...";}, (14000));
            setTimeout(function() {document.getElementById('stat').textContent = "Процесс..";document.title = "Процесс..";}, (16000));
            setTimeout(function() {document.getElementById('stat').textContent = "Процеss...";document.title = "Процеss...";}, (18000));
            setTimeout(function() {document.getElementById('stat').textContent = "Процесс..";document.title = "Процесс..";}, (20000));
            // setTimeout(function() {document.getElementById('stat').textContent = "Запуск..."}, (22000));
            // setTimeout(function() {document.getElementById('stat').textContent = "Опа опа..."}, (23200));
        }, (300));
        }
            setTimeout(function() {$('.stat').hide();}, (24000));
        // }, (100));
    }, (100));
    valid=true;

    if (numn.length > 10 || numn.includes('+') == true ||numn.length == 9) {
        znumn=document.getElementById('numn').value;
        $("#numn").css({"backgroundColor":"#ffa0a0"});
        document.getElementById('numn').value='Введите номер верно';
        setTimeout(() => { 
            document.getElementById('numn').value=numn;
            $("#numn").css({"backgroundColor":"white"});
        }, 3000);
        znumn="";
        setTimeout(function() {znumn=numn;}, (150));
        setTimeout(function() {znumn="";}, (300));
        setTimeout(function() {znumn=numn;}, (450));
        setTimeout(function() {znumn="";}, (600));
        setTimeout(function() {znumn=numn;}, (750));
        valid = false;
    }

    if((fio.split(" ").length) - 1 != 2 || (fio.split(" ").length)-1 > 2){
        if(fio != ""){
            zfio=document.getElementById('fio').value;
            $("#fio").css({"backgroundColor":"#ffa0a0"},{"color":"red"});
            zfio=document.getElementById('fio').value='введите ФИО';
            setTimeout(() => {  
                zfio=document.getElementById('fio').value=fio;
                $("#fio").css({"backgroundColor":"white"});
            }, 3000);
            zfio="";
            setTimeout(function() {zfio=fio;}, (150));
            setTimeout(function() {zfio="";}, (300));
            setTimeout(function() {zfio=fio;}, (450));
            setTimeout(function() {zfio="";}, (600));
            setTimeout(function() {zfio=fio;}, (750));
            valid = false;
        }
    }
    
    // var e = document.getElementById("sta");
    // var value = e.value;
    // var status = e.options[e.selectedIndex].text;
    // if(status=="Определенные"){}

    if(mail.includes('@') != true){
        if(mail != ""){
            zmail=document.getElementById('mail').value;
            $("#mail").css({"backgroundColor":"#ffa0a0"});
            document.getElementById('mail').value='Введите email верно';
            setTimeout(() => {  
                document.getElementById('mail').value=mail;
                $("#mail").css({"backgroundColor":"white"});
            }, 3000);
            zmail="";
            setTimeout(function() {zmail=mail;}, (150));
            setTimeout(function() {zmail="";}, (300));
            setTimeout(function() {zmail=mail;}, (450));
            setTimeout(function() {zmail="";}, (600));
            setTimeout(function() {zmail=mail;}, (750));
            valid = false;
        }
    }
        
    if(desc.includes("Название") == true){
        if(desc != ""){
            zdesc=document.getElementById('desc').value;
            zdesc="";
            $("#desc").css({"backgroundColor":"#ffa0a0"});
            setTimeout(() => {  $("#desc").css({"backgroundColor":"white"}); }, 3000);
            setTimeout(function() {zdesc=desc;}, (150));
            setTimeout(function() {zdesc="";}, (300));
            setTimeout(function() {zdesc=desc;}, (450));
            setTimeout(function() {zdesc="";}, (600));
            setTimeout(function() {zdesc=desc;}, (750));
            valid = false;
        }
    }
    console.log(4)
    if(valid == true){
        var sites=[];console.log(44)
        if (ch1.checked) {sites.push($("#ch1").val());}
        if (ch2.checked) {sites.push($("#ch2").val());}
        if(ch3.checked) {sites.push($("#ch3").val());}
        if(ch4.checked) {sites.push($("#ch4").val());}
        if(ch5.checked) {sites.push($("#ch5").val());}
        if(ch6.checked) {sites.push($("#ch6").val());}
        if(ch7.checked) {sites.push($("#ch7").val());}
        if(ch8.checked) {sites.push($("#ch8").val());}
        if(ch9.checked) {sites.push($("#ch9").val());}
        if(ch10.checked) {sites.push($("#ch10").val());}
        if(ch11.checked) {sites.push($("#ch11").val());}
        if(ch12.checked) {sites.push($("#ch12").val());}
        if(ch13.checked) {sites.push($("#ch13").val());}
        if(ch14.checked) {sites.push($("#ch14").val());}
        if(ch15.checked) {sites.push($("#ch15").val());}
        if(ch16.checked) {sites.push($("#ch16").val());}
        if(ch17.checked) {sites.push($("#ch17").val());}
        if(ch18.checked) {sites.push($("#ch18").val());}
        if(ch19.checked) {sites.push($("#ch19").val());}
        if(ch20.checked) {sites.push($("#ch20").val());}
        if(ch21.checked) {sites.push($("#ch21").val());}
        if(ch22.checked) {sites.push($("#ch22").val());}
        if(ch23.checked) {sites.push($("#ch23").val());}
        if(ch24.checked) {sites.push($("#ch24").val());}
        if(ch25.checked) {sites.push($("#ch25").val());}
        if(ch26.checked) {sites.push($("#ch26").val());}
        if(ch27.checked) {sites.push($("#ch27").val());}
        if(ch28.checked) {sites.push($("#ch28").val());}
        if(ch29.checked) {sites.push($("#ch29").val());}
        if(ch30.checked) {sites.push($("#ch30").val());}
        if(ch31.checked) {sites.push($("#ch31").val());}
        if(ch32.checked) {sites.push($("#ch32").val());}
        if(ch33.checked) {sites.push($("#ch33").val());}
        if(ch34.checked) {sites.push($("#ch34").val());}
        if(ch35.checked) {sites.push($("#ch35").val());}
        if(ch36.checked) {sites.push($("#ch36").val());}
        if(ch37.checked) {sites.push($("#ch37").val());}
        if(ch38.checked) {sites.push($("#ch38").val());}
        if(ch39.checked) {sites.push($("#ch39").val());}
        if(ch40.checked) {sites.push($("#ch40").val());}
        if(ch41.checked) {sites.push($("#ch41").val());}
        if(ch42.checked) {sites.push($("#ch42").val());}
        if(ch43.checked) {sites.push($("#ch43").val());}
        if(ch44.checked) {sites.push($("#ch44").val());}
        if(ch45.checked) {sites.push($("#ch45").val());}
        if(ch46.checked) {sites.push($("#ch46").val());}
        if(ch47.checked) {sites.push($("#ch47").val());}
        if(ch48.checked) {sites.push($("#ch48").val());}
        if(ch49.checked) {sites.push($("#ch49").val());}
        if(ch50.checked) {sites.push($("#ch50").val());}
        // if(ch51.checked) {sites.push($("#ch51").val());}
        // if(ch52.checked) {sites.push($("#ch52").val());}
        // if(ch53.checked) {sites.push($("#ch53").val());}
        // if(ch54.checked) {sites.push($("#ch54").val());}
        // if(ch55.checked) {sites.push($("#ch55").val());}
        // if(ch56.checked) {sites.push($("#ch56").val());}
        // if(ch57.checked) {sites.push($("#ch57").val());}
        // if(ch58.checked) {sites.push($("#ch58").val());}
        // if(ch59.checked) {sites.push($("#ch59").val());}
        // if(ch60.checked) {sites.push($("#ch60").val());}
        // if(ch61.checked) {sites.push($("#ch61").val());}
        // if(ch62.checked) {sites.push($("#ch62").val());}
        // console.log(status)
        if(sss==1){
            var namecl = document.getElementById('namecl').value;
    var fio = document.getElementById('fio').value;
    var city = document.getElementById('city').value;
    var numn = document.getElementById('numn').value;
    var cityr = document.getElementById('cityr').value;
    var ciadress = document.getElementById('ciadress').value;
    var timework = document.getElementById('timework').value;
    var street = document.getElementById('street').value;
    var mail = document.getElementById('mail');
    var home = document.getElementById('home').value;
    var keysl = document.getElementById('keysl').value;
    var adress = document.getElementById('adress').value;
    var desc = document.getElementById('desc').value;
    var tupecl = document.getElementById('tupecl').value;
    var status = document.getElementById('status').value;
    var passw = document.getElementById('passw').value;
    var urll = document.getElementById('urll').value;
    var otr1 = document.getElementById('otr1').value;
    var otr2 = document.getElementById('otr2').value;
    var notwww = document.getElementById('notwww').value;
    var a=document.getElementById('sta');
    // var sta=a.options[a.selectedIndex].text;
    var ind = document.getElementById('ind').value;
    var url = document.getElementById('urll').value;
    var podd=document.getElementById('podd').value;

    var mail = document.getElementById('mail').value;
        }

        if(status=="Региональные"){
            var e = document.getElementById("selcity");
            var value = e.value;
            var cia = e.options[e.selectedIndex].text;
            eel.conti(cia,status,urli,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numn,numn,namepers,fio,f,i,o,timework,urll,mail,keysl,desc,tupecl,passw,login,numn,numn,numn,numn,shcir,regi,ob,bb,ind,sites,podd);
        }
        else{cia='';
        eel.conti(cia,status,urli,otr1,otr2,urli,notwww,namecl,unamecl,city,cityr,ciadress,street,home,adress,numn,numn,namepers,fio,f,i,o,timework,urll,mail,keysl,desc,tupecl,passw,login,numn,numn,numn,numn,shcir,regi,ob,bb,ind,sites,podd);
        }}
};

function opr() {
    $('#status').hide();
}
// var mail = document.getElementById('mail').value;
// mail.oninput = function() {
//     eel.logg(mail.value);
//             eel.expose(she);
//             function she(qqq){
//                 login=qqq;
//             }
//         }
function getRandomInt(min, max) {
    min = Math.ceil(min);
    max = Math.floor(max);
    return Math.floor(Math.random() * (max - min + 1)) + min;
  }
function res(valid) {
    var namecl = document.getElementById('namecl').value;
    var fio = document.getElementById('fio').value;
    var city = document.getElementById('city').value;
    var numn = document.getElementById('numn').value;
    var cityr = document.getElementById('cityr').value;
    var ciadress = document.getElementById('ciadress').value;
    var timework = document.getElementById('timework').value;
    var street = document.getElementById('street').value;
    var mail = document.getElementById('mail');
    var home = document.getElementById('home').value;
    var keysl = document.getElementById('keysl').value;
    var adress = document.getElementById('adress').value;
    var desc = document.getElementById('desc').value;
    var tupecl = document.getElementById('tupecl').value;
    var status = document.getElementById('status').value;
    var passw = document.getElementById('passw').value;
    var urll = document.getElementById('urll').value;
    var otr1 = document.getElementById('otr1').value;
    var otr2 = document.getElementById('otr2').value;
    var notwww = document.getElementById('notwww').value;
    var a=document.getElementById('sta');
    var sta=a.options[a.selectedIndex].text;
    var ind = document.getElementById('ind').value;
    var url = document.getElementById('urll').value;
    var podd=document.getElementById('podd').value;

    var mail = document.getElementById('mail');
    var pmail="";
    if(mail.value==""){
        mail=mail.value
        console.log(mail)
        mail=url.substr(8);
        console.log(mail)
        mail=mail.split('/')[0];
        console.log(mail)
        y=mail.split('.')[0];
        console.log(y)
        mail=y+"@"+mail.split('.')[1]+"."+mail.split('.')[2]
        pmail=mail
        //.slice(0, -1)
        console.log(mail)
        // mail=mail.substr(4)
    }

mail.oninput = function() {
eel.logg(mail.value);
        eel.expose(she);
        function she(qqq){
            login=qqq;
        }
    }
    console.log(1)
    
    if(fio==""){
        fio="Дронов Михаил Иванович";
        f="Дронов";
        i="Михаил";
        o="Иванович";
    }
   if(pmail!=mail){mail=mail.value;}
    
    if(timework==""){timework="Круглосуточно, ежедневно";}
    if(keysl==""){keysl="нарколог на дом, вывод из запоя, лечение от алкоголизма, кодирование от алкоголизма, наркологическая помощь, лечение наркомании";}
    if(desc==""){
    iki=getRandomInt(1,20)
    console.log(iki)
    // iki=iki
    switch (iki) {
        case 7:
            desc=namecl+" предоставляет профессиональную наркологическую помощь прямо на дом. Мы осуществляем вывод из запоя и предлагаем эффективное лечение от алкоголизма и наркомании. Наши наркологи, обладая богатым опытом в области лечения зависимостей, применяют различные подходы и методики, включая кодирование от алкоголизма."
            break;
        case 1:
            desc="Наша клиника "+namecl+" предлагает профессиональную помощь и поддержку для пациентов, страдающих от наркомании. Мы реализуем современные методы лечения наркомании, чтобы помочь пациентам избавиться от зависимости и вернуться к нормальной жизни. Наши опытные наркологи сделают все возможное, чтобы помочь вам преодолеть зависимость и начать новую, здоровую жизнь."
            break;
        case 2:
            desc="Лечение алкоголизма - это сложный процесс, требующий профессионального вмешательства. "+namecl+" предоставляет комплексную помощь для пациентов, страдающих от алкоголизма, помогая им преодолеть зависимость и восстановить физическое и психологическое здоровье."
            break;
        case 3:
            desc=namecl+" предлагает передовые методы диагностики и лечения алкоголизма. Наши наркологи имеют богатый опыт и знания в области практической медицины, и мы всегда стремимся применять новейшие методики для достижения лучших результатов. Наши наркологи на дому готовы оказать квалифицированную помощь в выводе из запоя, лечении алкоголизма и наркомании."
            break;
        case 4:
            desc=namecl+" - Лечебный центр, где можно получить качественное обслуживание. Верное лечение снимает больной от тяжелой разрушающей жизнь патологии. Мы идем в ногу со временем, совмещая богатый опыт и знания в области клинической практики с новаторскими методами диагностики и лечения алкоголизма."
            break;
        case 5:
            desc=namecl+" - Медицинский центр, где можно получить качественную помощь. Правильное лечение способствует излечению пациента от тяжелой разрушающей жизнь патологии. Мы придерживаемся передовых методов, сочетая долгое практическое обучение и компетенцию в области медицины с современными технологиями диагностики и лечения алкоголизма и наркомании."
            break;
        case 6:
            desc=namecl+" - это медицинское заведение, где предоставляется профессиональная помощь. Подходящее лечение освобождает пациента от тяжелых патологий, препятствующих полноценной жизни. Мы всегда на шаг впереди, объединяя широкий опыт и знания в области клинической медицины с передовыми методиками диагностики и лечения алкогольной зависимости."
            break;
        case 8:
            desc=namecl+" представляет собой учреждение здравоохранения, где можно получить высококвалифицированную медицинскую помощь. Эффективное лечение позволяет избавиться от тяжелых патологий, разрушающих здоровье. Мы гармонично сочетаем богатый опыт и знания в области практической медицины с инновационными методами диагностики и терапии алкогольной зависимости."
            break;
        case 9:
            desc=namecl+" предоставляет высококачественную помощь в лечении зависимостей. Мы специализируемся на выводе из запоя, кодировании от алкоголизма и лечении наркомании. Наши опытные специалисты обеспечивают индивидуальный подход и эффективное восстановление здоровья. Наши наркологи на дому готовы оказать квалифицированную помощь в выводе из запоя, лечении алкоголизма и наркомании."
            break;
        case 10:
            desc=namecl+" предлагает широкий спектр услуг для борьбы с зависимостью. Наши опытные наркологи на дому оказывают наркологическую помощь, включая вывод из запоя, лечение алкоголизма и наркомании. Мы также предоставляем услуги кодирования от алкогольной зависимости."
            break;
        case 11:
            desc=" В центре "+namecl+" вы найдете индивидуальный подход к каждому пациенту. Мы предлагаем профессиональное лечение от алкоголизма и наркомании, проводим вывод из запоя и осуществляем кодирование, чтобы помочь вам вернуть контроль над своей жизнью. Применяем различные подходы и методики, включая кодирование от алкоголизма."
            break;
        case 12:
            desc=namecl+" обеспечивает профессиональную наркологическую помощь на дому, включая вывод из запоя, лечение алкоголизма и наркомании, а также кодирование от зависимости. Мы стремимся обеспечить каждого пациента индивидуальным и качественным подходом к выздоровлению."
            break;
        case 13:
            desc=namecl+" - это место, где каждый пациент получает индивидуальный подход и высококвалифицированную помощь. Мы специализируемся на лечении наркомании, выводе из запоя и кодировании от алкогольной зависимости. Наши специалисты создадут для вас персонализированную программу восстановления."
            break;
        case 14:
            desc="В "+namecl+" нашей клинике наркологической помощи мы предлагаем современные методики и тщательный медицинский подход к каждому пациенту. У нас вы найдете профессиональное лечение от алкогольной и наркотической зависимостей, а также эффективное кодирование, помогающее избавиться от вредных привычек."
            break;
        case 15:
            desc=namecl+" - это место, где вы найдете понимание, поддержку и компетентное лечение. Мы предлагаем широкий спектр услуг, включая вывод из запоя, лечение алкогольной и наркотической зависимостей, а также кодирование, обеспечивая вам возможность начать новую жизнь."
            break;
        case 16:
            desc=namecl+" предоставляет широкий спектр услуг для борьбы с зависимостью. Мы специализируемся на эффективном выводе из запоя, индивидуальном лечении от алкогольной и наркотической зависимости, а также предлагаем надежное кодирование для укрепления результатов. Наша команда опытных специалистов готова поддержать каждого пациента на пути к здоровой и безопасной жизни."
            break;
        case 17:
            desc="В "+namecl+" вы найдете не только качественное лечение, но и заботливое отношение к каждому пациенту. Мы предоставляем услуги вывода из запоя с использованием передовых методов, эффективное лечение алкогольной и наркотической зависимостей, а также профессиональное кодирование для стойкого избавления от привычек."
            break;
        case 18:
            desc=namecl+" гарантирует индивидуальный и комплексный подход к каждому пациенту. Мы специализируемся на выводе из запоя, лечении алкогольной и наркотической зависимостей, а также проводим эффективное кодирование для укрепления результата. Наши опытные наркологи сделают все возможное, чтобы помочь вам преодолеть зависимость и начать новую, здоровую жизнь."
            break;
        case 19:
            desc=namecl+" - это место, где вы найдете не только качественное лечение, но и поддержку на каждом этапе вашего выздоровления. Мы специализируемся на выводе из запоя, лечении алкогольной и наркотической зависимостей, а также предлагаем профессиональное кодирование для стойкого результата. Наша цель - помочь вам вернуться к полноценной жизни без зависимости."
            break;
        case 20:
            desc="В "+namecl+" вы встретите теплую атмосферу заботы и профессионального отношения. Мы предлагаем широкий спектр услуг, включая вывод из запоя, комплексное лечение алкогольной и наркотической зависимостей, а также эффективное кодирование для предотвращения рецидивов. Наша команда готова помочь вам преодолеть трудности и вернуть контроль над своей жизнью."
            break;
        default:
            desc=namecl+" - Медицинское учреждение, в котором можно получить профессиональную помощь. Правильное лечение освобождает больного от тяжелой разрушающей жизнь патологии. Мы идем в ногу со временем, совмещая богатый опыт и знания в области практической медицины с новейшими методиками диагностики и лечения алкоголизма."

    }
    }
    // if(desc==""){desc=namecl+" - Медицинское учреждение, в котором можно получить профессиональную помощь. Правильное лечение освобождает больного от тяжелой разрушающей жизнь патологии. Мы идем в ногу со временем, совмещая богатый опыт и знания в области практической медицины с новейшими методиками диагностики и лечения алкоголизма.";}
    if(passw==""){passw="LW9Tx44d";}
    if(tupecl==""){tupecl="Клиника наркологической помощи";}
    if(valid){console.log(2)
        ca(sta,otr1,otr2,"urli",notwww,namecl,"unamecl",city,cityr,ciadress,street,home,adress,numn,"000","namepers",fio,"f","i","o",timework,urll,mail,keysl,desc,tupecl,passw,"login123",numn,numn,numn,numn," "," "," ","Ф",ind,podd);
    }
    else{
        // eel.logg(mail);
        // eel.expose(she);
        // function she(qqq){
        //     login=qqq;
        // }
        br="<br>";
        info=document.getElementById('info');
        info.innerHTML='<div id="nameclz1" style="font-weight: 600;display: contents;">Название:</div><p id="nameclz" style="display: contents;">'+namecl+'</p><button type="button" onclick="cop1()">Копировать</button>'+br;
        info.innerHTML+='<div id="unameclz1" style="font-weight: 600;display: contents;">Оф. название:</div><div id="unameclz" style="display: contents;">ООО \"'+namecl+'\"'+'</div><button type="button" onclick="cop2()">Копировать</button>'+br;
        info.innerHTML+='<div id="cityz1" style="font-weight: 600;display: contents;">Город:</div><div id="cityz" style="display: contents;">'+city+'</div><button type="button" onclick="cop3()">Копировать</button>'+br;
        info.innerHTML+='<div id="cityrz1" style="font-weight: 600;display: contents;">Область:</div><div id="cityrz" style="display: contents;">'+cityr+'</div><button type="button" onclick="cop4()">Копировать</button>'+br;
        info.innerHTML+='<div id="ciadressz1" style="font-weight: 600;display: contents;">Полный адрес:</div><div id="ciadressz" style="display: contents;">'+ciadress+'</div><button type="button" onclick="cop5()">Копировать</button>'+br;
        info.innerHTML+='<div id="adressz1" style="font-weight: 600;display: contents;">Адрес:</div><div id="adressz" style="display: contents;">'+adress+'</div><button type="button" onclick="cop6()">Копировать</button>'+br;
        info.innerHTML+='<div id="streetz1" style="font-weight: 600;display: contents;">Улица:</div><div id="streetz" style="display: contents;">'+street+'</div><button type="button" onclick="cop7()">Копировать</button>'+br;
        info.innerHTML+='<div id="homez1" style="font-weight: 600;display: contents;">Дом:</div><div id="homez" style="display: contents;">'+home+'</div><button type="button" onclick="cop8()">Копировать</button>'+br;
        info.innerHTML+='<div id="indz1" style="font-weight: 600;display: contents;">Индекс:</div><div id="indz" style="display: contents;">'+ind+'</div><button type="button" onclick="cop9()">Копировать</button>'+br;
        info.innerHTML+='<div id="fioz1" style="font-weight: 600;display: contents;">ФИО:</div><div id="fioz" style="display: contents;">'+fio+'</div><button type="button" onclick="cop10()">Копировать</button>'+br;
        info.innerHTML+='<div id="numnz1" style="font-weight: 600;display: contents;">Номер:</div><div id="numnz" style="display: contents;">+7'+numn+'</div><button type="button" onclick="cop11()">Копировать</button>'+br;
        info.innerHTML+='<div id="timeworkz1" style="font-weight: 600;display: contents;">Время работы:</div><div id="timeworkz" style="display: contents;">'+timework+'</div><button type="button" onclick="cop12()">Копировать</button>'+br;
        info.innerHTML+='<div id="urllz1" style="font-weight: 600;display: contents;">URL:</div><div id="urllz" style="display: contents;">'+urll+'</div><button type="button" onclick="cop13()">Копировать</button>'+br;
        
        info.innerHTML+='<div id="passwz1" style="font-weight: 600;display: contents;">Пароль:</div><div id="passwz" style="display: contents;">'+passw+'</div><button type="button" onclick="cop15()">Копировать</button>'+br;
        info.innerHTML+='<div id="mailz1" style="font-weight: 600;display: contents;">Почта:</div><div id="mailz" style="display: contents;">'+mail+'</div><button type="button" onclick="cop16()">Копировать</button>'+br;
        info.innerHTML+='<div id="keyslz1" style="font-weight: 600;display: contents;">Ключевые слова:</div><div id="keyslz" style="display: contents;">'+keysl+'</div><button type="button" onclick="cop17()">Копировать</button>'+br+br;
        info.innerHTML+='<div id="descz1" style="font-weight: 600;display: contents;">Описание:</div><div id="descz" style="display: contents;">'+desc+'</div><button type="button" onclick="cop18()">Копировать</button>'+br+br;
        info.innerHTML+='<div id="tupeclz1" style="font-weight: 600;display: contents;">Сфера:</div><div id="tupeclz" style="display: contents;">'+tupecl+'</div><button type="button" onclick="cop19()">Копировать</button>'+br;
        info.innerHTML+='<div id="loginz1" style="font-weight: 600;display: contents;">Логин:</div><div id="loginz" style="display: contents;">'+login+'</div><button type="button" onclick="cop14()">Копировать</button>'+br;
    }
};

function cop1(){
    elCo = document.getElementById('nameclz');
    teCo = elCo.innerText;
    navigator.clipboard.writeText(teCo);
}
function cop2(){elCo = document.getElementById('unameclz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop3(){elCo = document.getElementById('cityz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop4(){elCo = document.getElementById('cityrz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop5(){elCo = document.getElementById('ciadressz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop6(){elCo = document.getElementById('adressz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop7(){elCo = document.getElementById('streetz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop8(){elCo = document.getElementById('homez');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop9(){elCo = document.getElementById('indz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop10(){elCo = document.getElementById('fioz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop11(){elCo = document.getElementById('numnz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop12(){elCo = document.getElementById('timeworkz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop13(){elCo = document.getElementById('urllz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop14(){elCo = document.getElementById('loginz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop15(){elCo = document.getElementById('passwz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop16(){elCo = document.getElementById('mailz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop17(){elCo = document.getElementById('keyslz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop18(){elCo = document.getElementById('descz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
function cop19(){elCo = document.getElementById('tupeclz');teCo = elCo.innerText;navigator.clipboard.writeText(teCo);}
            
function getinfo(){
    var namecl = document.getElementById('namecl').value;
    var fio = document.getElementById('fio').value;
    var city = document.getElementById('city').value;
    var numn = document.getElementById('numn').value;
    var cityr = document.getElementById('cityr').value;
    var ciadress = document.getElementById('ciadress').value;
    var timework = document.getElementById('timework').value;
    var street = document.getElementById('street').value;
    var mail = document.getElementById('mail').value;
    var home = document.getElementById('home').value;
    var keysl = document.getElementById('keysl').value;
    var adress = document.getElementById('adress').value;
    var desc = document.getElementById('desc').value;
    var tupecl = document.getElementById('tupecl').value;
    var status = document.getElementById('status').value;
    var passw = document.getElementById('passw').value;
    var urll = document.getElementById('urll').value;
    var otr1 = document.getElementById('otr1').value;
    var otr2 = document.getElementById('otr2').value;
    var notwww = document.getElementById('notwww').value;
    var a=document.getElementById('sta');
    var sta=a.options[a.selectedIndex].text;
    var ind = document.getElementById('ind').value;
    //ca(sta,otr1,otr2,"urli",notwww,namecl,"unamecl",city,cityr,ciadress,street,home,adress,numn,"000","namepers",fio,"f","i","o",timework,urll,mail,keysl,desc,tupecl,passw,"login123",numn,numn,numn,numn," "," "," ","Ф",ind);
    document.getElementById('info').textContent = 'Название: '+namecl;
}
$("#select_all").click(function() {
    $(':checkbox').prop('checked', this.checked);
  });
var good=0;
  function goodini(){
    
    if(good==1){
        $('body').addClass("dark-w-col");
    $('h1').addClass("h1-dark-w");
    $(".btn-menuu").css({"opacity":"0.9"});
    $(".btn").addClass("btn-w");
    // $(".modal-content").css({"background":"#212121"});
    // $(".btn-close").css({"background":"red"});
    // $(".btn-close").css({"width":"5%"});
    }
if(good==0){
    $('body').addClass("dark-col");
    $('h1').addClass("h1-dark");
    $(".btn-menuu").css({"opacity":"0.9"});
    $(".modal-content").css({"background":"#212121"});
    $(".btn-close").css({"background":"red"});
    $(".btn-close").css({"width":"5%"});
    good=1;
    }
    //modal-content
  }
var w=0  
function oon(){
    
    if(w==0){
        w==1
        eel.oon();}
    
}
eel.expose(exi);
function exi(){
    r=document.getElementById('resres').textContent = "Оплатить"
    $("#resres").css({"background":"green"});
    $('#resres').attr( 'onclick', '' );
    $('#resres').attr( 'data-bs-toggle', 'modal' );
    $('#resres').attr( 'data-bs-target', '#exampleModalupd1' );
    // $('#resres').hide();
    }
eel.expose(goprog);
function goprog(){
    document.title = "Запуск...";
    setTimeout(function() {document.title = "CATALO 7";}, (2500));
}

    