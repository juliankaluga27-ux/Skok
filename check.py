from pathlib import Path
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.getenv('CHROME',str(Path('../chrome').resolve())),args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 page=browser.new_page(viewport={'width':320,'height':650})
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.goto(Path('index.html').resolve().as_uri())
 assert not errors,errors
 assert [page.locator('.tabs button').nth(k).inner_text() for k in range(3)]==['Angielski','Muzyka','Matematyka']
 page.get_by_text('Profil',exact=True).click()
 assert 'Jailbreak' not in page.locator('main').inner_text()
 page.get_by_text('Ustawienia').click()
 assert 'Matematyka · beta' in page.locator('main').inner_text() and 'Muzyka · beta' not in page.locator('main').inner_text()
 page.locator('[onclick="toggleMath()"]').click()
 page.get_by_text('Nauka',exact=True).click()
 assert page.get_by_role('button',name='Muzyka',exact=True).count()==1 and page.get_by_role('button',name='Matematyka',exact=True).count()==0
 page.get_by_text('Muzyka',exact=True).click()
 page.get_by_text('Zagraj piosenkę').click()
 page.get_by_role('button',name='Zagraj we własnym tempie  →').first.click()
 page.get_by_role('button',name='Zagraj  →').click()
 page.locator('.keys button').first.click()
 assert page.evaluate('P')==1
 assert page.evaluate("document.getElementById('track').style.transform")=='translateX(-48px)'
 assert page.evaluate("ctx.state")=='running'
 page.get_by_text('×',exact=True).click()
 page.evaluate("for(var n=0;n<7;n++)document.querySelector('.brand').click()")
 assert page.evaluate('S.c')==0
 page.reload()
 assert page.evaluate('S.secret&&S.math===false')
 page.get_by_text('Angielski',exact=True).click()
 page.evaluate('start(5,0);begin();P=5;ask()')
 assert page.get_by_text('Zapisz to, co słyszysz').is_visible()
 assert 'Good morning' not in page.locator('main').inner_text()
 page.get_by_text('Odtwórz',exact=False).click()
 page.wait_for_function('dictation.currentTime>0.02')
 page.fill('#entry','good morning')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Brawo!').is_visible()
 assert page.evaluate('Object.keys(audioFiles).length')==600
 page.evaluate('home(0);goLesson(11,0)')
 assert page.get_by_text('Test na przeskoczenie',exact=True).is_visible()
 page.get_by_text('Zacznij test').click()
 solve="""function(correct){
 if(['wybor','slowo','rozumienie'].indexOf(mode)>=0)answer(correct?options.indexOf(answerText):-1,null);
 else if(mode==='kolejnosc'){
  if(correct){answerText.split(' ').forEach(function(word){addWord(words.findIndex(function(candidate,k){return candidate===word&&chosen.indexOf(k)<0}))});checkWords()}
  else feedback(false,'');
 }else{document.getElementById('entry').value=correct?answerText:'niepoprawna odpowiedź';typed()}
 advance();
 }"""
 page.evaluate('(' + solve + ')(false)')
 for n in range(1,10):page.evaluate('(' + solve + ')('+str(n>=3).lower()+')')
 assert page.get_by_text('7 / 10').is_visible()
 assert not page.evaluate('unlocked(12)')
 page.evaluate('beginJump(11)')
 for n in range(10):page.evaluate('(' + solve + ')('+str(n>=2).lower()+')')
 assert page.get_by_text('8 / 10').is_visible()
 page.reload()
 assert page.evaluate('unlocked(12)&&isSkipped(11,0)')
 assert page.evaluate('!S.d["1-11-0"]')
 page.evaluate('course(1);goLesson(12,0)')
 assert page.get_by_text('Trenuj dopasowywanie').is_visible()
 page.evaluate('course(1);start(16,0);begin();P=3;ask()')
 assert page.get_by_text('Wybierz brakujące słowo').is_visible()
 assert page.evaluate('options.length==3&&options.indexOf(answerText)>=0&&document.querySelector("main .card b").textContent.indexOf("_____")>=0')
 page.get_by_role('button',name=page.evaluate('answerText'),exact=True).click()
 assert page.get_by_text('Brawo!').is_visible()
 page.evaluate('P=6;ask()')
 assert page.get_by_text('Posłuchaj i wybierz znaczenie').is_visible()
 assert 'Where is the checkout' not in page.locator('main').inner_text()
 page.get_by_text('Odtwórz',exact=False).click()
 page.wait_for_function('dictation.currentTime>0.02')
 page.get_by_role('button',name=page.evaluate('answerText'),exact=True).click()
 assert page.get_by_text('Brawo!').is_visible()
 page.screenshot(path='/tmp/claude-0/s/929641436219/scratchpad/meaning.png')
 page.evaluate('csvMenu()')
 page.locator('#upload').set_input_files('Skok-przyklad.csv')
 page.wait_for_function("document.getElementById('paste').value.length>0")
 page.get_by_role('button',name='Importuj kursy',exact=True).click()
 assert 'Hiszpański' in page.locator('main').inner_text()
 page.goto(Path('Skok-'+open('VERSION').read().strip()+'.html').resolve().as_uri())
 page.evaluate("course(1);start(0,0);begin();P=5;ask()")
 page.get_by_text('Odtwórz',exact=False).click()
 page.wait_for_function('dictation.currentTime>0.02')
 # Jedna literówka jest akceptowana, dwie już nie
 page.goto(Path('index.html').resolve().as_uri())
 page.evaluate("course(1);start(5,1);begin();P=4;ask()")
 assert page.evaluate('mode')=='wpisz'
 page.fill('#entry',page.evaluate('answerText').replace('a','e',1) if 'a' in page.evaluate('answerText') else page.evaluate('answerText')+'x')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Dobrze, ale jest literówka').is_visible()
 page.evaluate('ask()');page.fill('#entry','zupelnie co innego')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Poprawnie:',exact=False).first.is_visible() and not page.get_by_text('literówka').is_visible()
 # Moduły po 100 lekcji i przeskok, który zalicza też wcześniejsze rozdziały
 page.evaluate("localStorage.clear();S={c:1,x:0,d:{},days:{},errors:{},passed:{}};save();home(0)")
 mods=[page.locator('.module').nth(k).inner_text() for k in range(page.locator('.module').count())]
 assert len(mods)==4 and 'Pre A1' in mods[0] and '0 z 25' in mods[0] and 'A1 · Start' in mods[1] and 'A2' in mods[2] and '0 z 50' in mods[2] and 'B1' in mods[3] and '0 z 50' in mods[3],mods
 assert page.evaluate('D[1].length')==30 and page.evaluate('D[1][0][0]')=='Pierwsze słowa'
 page.evaluate('beginJump(12)')
 for n in range(10):page.evaluate('(' + solve + ')(true)')
 assert page.evaluate('S.passed[0]&&S.passed[3]&&S.passed[11]&&S.passed[12]&&!S.passed[13]')
 page.evaluate('home(0)')
 assert '25 z 25' in page.locator('.module').nth(1).inner_text() and '15 z 50' in page.locator('.module').nth(2).inner_text()
 # 3.7: migracja postępu z angielskiego o 5 rozdziałów i zaliczenie poziomu Pre A1
 page.evaluate("localStorage.skok1=JSON.stringify({c:1,x:5,d:{'1-2-1':1,'2-3-0':1},days:{},errors:{'1-0-0':2},best:{'1-1-1':90},passed:{0:true,3:true},resume:3,v2:true,v35:true})")
 page.reload()
 assert page.evaluate("S.d['1-7-1']===1&&!S.d['1-2-1']&&S.d['2-3-0']===1&&S.errors['1-5-0']===2&&S.best['1-6-1']===90&&S.passed[5]&&S.passed[8]&&S.passed[0]&&S.passed[4]&&!S.passed[6]&&S.resume===8&&S.v37")
 page.evaluate("localStorage.skok1=JSON.stringify({c:1,x:0,d:{},days:{},errors:{},v2:true,v35:true})");page.reload()
 assert page.evaluate("S.v37&&!(S.passed&&S.passed[0])")
 # Muzyka: tryb W rytmie z procentem poprawności
 page.evaluate("S.c=2;save();start(4,5);begin()")
 assert page.locator('.rnote').count()==page.evaluate('Q.length') and page.locator('.rline').count()==1
 page.evaluate('rStart()')
 page.evaluate("""(function(){var n=R.items.length;for(var k=0;k<n;k++){R.start=nowT()-R.items[k].at*R.spb;rkey(k%2?R.items[k].n:(R.items[k].n+1)%8)}R.start=nowT()-(R.total+2)*R.spb})()""")
 page.wait_for_selector('.hero h1')
 pct=page.evaluate('Math.round(100*Math.floor(Q.length/2)/Q.length)')
 assert page.locator('.hero h1').inner_text()==str(pct)+'%',(page.locator('.hero h1').inner_text(),pct)
 page.evaluate("start(4,5);begin();rStart()")
 page.evaluate("""(function(){for(var k=0;k<R.items.length;k++){R.start=nowT()-R.items[k].at*R.spb;rkey(R.items[k].n)}R.start=nowT()-(R.total+2)*R.spb})()""")
 page.wait_for_selector('.hero h1')
 assert page.locator('.hero h1').inner_text()=='100%' and page.evaluate("S.d['2-4-5']===1&&S.best['2-4-5']===100")
 page.evaluate('playlist()')
 assert 'Najlepszy wynik w rytmie: 100%' in page.locator('main').inner_text() and 'z pamięci' not in page.locator('main').inner_text().lower()
 # Muzyka (już nie beta): pianino z próbek, nowe piosenki i wolna gra
 page.goto(Path('index.html').resolve().as_uri())
 page.evaluate('course(2)')
 page.evaluate('course(2)')
 page.get_by_text('Wolna gra',exact=False).click()
 page.locator('.keys button').nth(4).click()
 page.wait_for_function('pianoBuf.filter(Boolean).length===8')
 page.locator('.keys button').nth(0).click()
 assert page.locator('#played').inner_text()=='G C'
 page.evaluate('playlist()')
 assert page.get_by_role('button',name='Zagraj we własnym tempie  →',exact=True).count()==17 and 'Kumbaja' in page.locator('main').inner_text() and 'Gdy święci maszerują' in page.locator('main').inner_text()
 assert page.locator('.card .primary').first.inner_text().strip().endswith('W rytmie · na punkty')
 # Matematyka beta: moduł 25 lekcji, dokładne liczby bez tolerancji literówek
 page.evaluate("course(3)")
 assert page.locator('.module').count()==1 and '0 z 100' in page.locator('.module').inner_text() and 'beta' in page.locator('.hero').inner_text().lower()
 page.evaluate("start(3,3);begin();P=1;ask()")
 assert page.evaluate('mode')=='wpisz' and page.get_by_text('Wpisz odpowiedź').is_visible()
 assert page.locator('#entry').get_attribute('inputmode')=='decimal'
 page.fill('#entry',page.evaluate('answerText').replace(',','.')+' ')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Brawo!').is_visible()
 page.evaluate("P=1;ask()")
 page.fill('#entry',page.evaluate("String(+answerText.replace(',','.')+1).replace('.',',')"))
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Poprawnie:',exact=False).first.is_visible() and not page.get_by_text('literówka').is_visible()
 page.evaluate("P=0;ask()")
 assert page.evaluate('mode')=='wybor' and page.locator('main .choice').count()==3
 page.get_by_role('button',name=page.evaluate('answerText'),exact=True).click()
 assert page.get_by_text('Brawo!').is_visible()
 # Kursy CSV z wersji 3.4 przesuwają się z numeru 3 na 4 razem z postępem
 page.evaluate("localStorage.skokCSV=JSON.stringify([['Test',[['R',[['L','T',[['q','a','b','c','wybor']]]]]]]]);localStorage.skok1=JSON.stringify({c:3,x:5,d:{'3-0-0':1,'1-0-0':1},days:{},errors:{'3-1-0':1},v2:true,secret:false})")
 page.reload()
 assert page.evaluate("S.c===4&&S.d['4-0-0']===1&&S.d['1-5-0']===1&&!S.d['3-0-0']&&S.errors['4-1-0']===1")
 page.evaluate("localStorage.clear();S={c:2,x:0,d:{},days:{},errors:{},v2:true,v35:true};save();home(0)")
 # Pion i poziom: klawiatura mieści się na ekranie telefonu w poziomie
 page.set_viewport_size({'width':568,'height':320})
 page.evaluate('start(6,4);begin()')
 box=page.locator('.keys button').first.bounding_box()
 assert box['height']<=112 and box['width']>50,box
 assert page.evaluate("document.querySelector('.keys').getBoundingClientRect().bottom")<=320
 page.screenshot(path='/tmp/claude-0/s/929641436219/scratchpad/landscape.png')
 page.set_viewport_size({'width':320,'height':650})
 # Zapis w pliku: iOS przekazuje plik jako window.SKOK_SAVED, a każdy zapis wraca przez messageHandlers.skok
 ctx2=browser.new_context(viewport={'width':320,'height':650})
 ctx2.add_init_script("""window.posted=[];window.webkit={messageHandlers:{skok:{postMessage:function(m){window.posted.push(m)}}}};
 window.SKOK_SAVED={app:'Skok',v:1,t:5,state:{c:1,x:321,d:{'1-0-0':1},days:{},errors:{},t:5,secret:true},csv:[]};""")
 p2=ctx2.new_page();p2.on('pageerror',lambda e: errors.append(str(e)))
 p2.goto(Path('index.html').resolve().as_uri())
 assert p2.evaluate('S.x')==321 and p2.evaluate('S.secret')
 p2.evaluate('S.x=400;save()')
 last=__import__('json').loads(p2.evaluate('posted[posted.length-1]'))
 assert last['app']=='Skok' and last['state']['x']==400
 p2.get_by_text('Profil',exact=True).click();p2.get_by_text('Ustawienia').click()
 assert 'skok-postep.json' in p2.locator('main').inner_text()
 # Kopia zapasowa: wczytanie z tekstu
 p2.get_by_text('Wczytaj kopię').click()
 p2.fill('#paste',__import__('json').dumps({'app':'Skok','v':1,'t':9,'state':{'c':1,'x':777,'d':{},'days':{},'errors':{}},'csv':[]}))
 p2.get_by_role('button',name='Wczytaj',exact=True).click()
 p2.wait_for_load_state()
 assert p2.evaluate('S.x')==777 or p2.evaluate('localStorage.skok1').find('777')>=0
 # Strażnik: bez integracji (przeglądarka) nic nie widać i nie ma błędów
 page.goto(Path('index.html').resolve().as_uri())
 page.evaluate("course(1);start(0,0);begin();finish()")
 assert page.locator('.straznik').count()==0 and page.evaluate('straznikEvents().length')==0
 page.evaluate('home(2)');assert 'Nagrody Strażnika' not in page.locator('main').inner_text()
 # Strażnik: podłożony plik nagród i przechwycone zdarzenia
 import json,datetime
 today=datetime.date.today().isoformat()
 rewards={'format':'straznik-rewards-1','updated':1,'enabled':True,'child':'Zosia','rules':{'lesson':5,'exam':15,'skok':20,'perfect':0,'repeat':False},'today':{'day':today,'earned':25,'max':60},'results':{}}
 ctx3=browser.new_context(viewport={'width':320,'height':650})
 ctx3.add_init_script("window.sent=[];window.webkit={messageHandlers:{straznik:{postMessage:function(m){window.sent.push(m)}}}};window.STRAZNIK_NAGRODY="+json.dumps(rewards)+";")
 p3=ctx3.new_page();p3.on('pageerror',lambda e: errors.append(str(e)));p3.on('console',lambda m: m.type=='error' and errors.append(m.text))
 p3.goto(Path('index.html').resolve().as_uri())
 def last():return json.loads(p3.evaluate('sent[sent.length-1]'))
 p3.evaluate("course(1);start(0,0);begin();miss={};fails=0;finish();finish()")
 assert p3.evaluate('sent.length')==1,'podwójne zgłoszenie'
 f=last();e=f['events'][-1]
 assert f['format']=='straznik-events-1' and f['app']=='Skok' and f['version']==open('VERSION').read().strip()
 assert e['type']=='lesson' and e['course']=='en' and e['key']=='1-0-0' and e['perfect'] and e['passed'] and e['xp']==15 and len(e['id'])<=80 and e['id'].startswith('skok-')
 assert p3.evaluate("JSON.parse(localStorage.skok1).d['1-0-0']")==1  # postęp zapisany przed zdarzeniem
 assert p3.get_by_text('🛡 Strażnik sprawdza…').is_visible()
 p3.evaluate("straznikUpdate(%s)"%json.dumps(dict(rewards,results={e['id']:{'minutes':5,'status':'ok','at':2}})))
 assert p3.get_by_text('🛡 Strażnik: +5 min').is_visible()
 # Powtórz lekcję: nowe ukończenie, nowe id, status repeat
 p3.get_by_text('Powtórz lekcję').click();p3.evaluate("begin();miss={};fails=0;finish()")
 f=last();e2=f['events'][-1]
 assert len(f['events'])==2 and e2['id']!=e['id'] and e2['key']=='1-0-0'
 p3.evaluate("straznikUpdate(%s)"%json.dumps(dict(rewards,results={e2['id']:{'minutes':0,'status':'repeat','at':3}})))
 assert p3.get_by_text('Za powtórkę dziś bez nagrody').is_visible()
 # Sprawdzian poniżej 80% za pierwszym razem: passed false; status limit
 p3.evaluate("start(0,4);begin();miss={0:1,1:1,2:1};fails=3;finish()")
 e3=last()['events'][-1]
 assert e3['type']=='exam' and e3['passed'] is False and e3['correct']==e3['total']-3 and not e3['perfect']
 p3.evaluate("straznikUpdate(%s)"%json.dumps(dict(rewards,results={e3['id']:{'minutes':0,'status':'limit','at':4}})))
 assert p3.get_by_text('Dzisiejsze nagrody już zebrane').is_visible()
 p3.evaluate("start(0,4);begin();miss={};fails=0;finish()")
 e4=last()['events'][-1];assert e4['type']=='exam' and e4['passed'] is True
 p3.evaluate("straznikUpdate(%s)"%json.dumps(dict(rewards,results={e4['id']:{'minutes':0,'status':'off','at':5}})))
 assert p3.locator('.straznik').count()==0
 # Matematyka, muzyka W rytmie i zdany przeskok
 p3.evaluate("course(3);start(0,0);begin();miss={};fails=0;finish()");assert last()['events'][-1]['course']=='math'
 p3.evaluate("course(2);start(4,5);begin();rStart()")
 p3.evaluate("""(function(){for(var k=0;k<R.items.length;k++){R.start=nowT()-R.items[k].at*R.spb;rkey(R.items[k].n)}R.start=nowT()-(R.total+2)*R.spb})()""")
 p3.wait_for_selector('.hero h1')
 m=last()['events'][-1];assert m['type']=='lesson' and m['course']=='music' and m['perfect']
 n=p3.evaluate('sent.length')
 p3.evaluate("beginJump(2)")
 for k in range(10):p3.evaluate('(' + solve + ')(false)')
 assert p3.evaluate('sent.length')==n,'niezdany przeskok nie jest zgłaszany'
 p3.evaluate("beginJump(2)")
 for k in range(10):p3.evaluate('(' + solve + ')(true)')
 j=last()['events'][-1];assert j['type']=='skok' and j['correct']==10 and j['key']=='1-2-4'
 # Bez odpowiedzi przez 8 sekund napis znika
 assert p3.locator('.straznik').count()==1;p3.wait_for_timeout(8300);assert p3.locator('.straznik').count()==0
 # Profil: karta nagród z zasadami z pliku
 p3.evaluate('home(2)');t=p3.locator('main').inner_text()
 assert 'Nagrody Strażnika' in t and 'Dziś: 25 z 60 min' in t and 'Lekcja +5 min · Egzamin +15 min · Skok +20 min' in t,t
 # Najwyżej 100 zdarzeń, a skok-postep.json bez nowych pól
 p3.evaluate("for(var k=0;k<105;k++){straznikRun++;straznikReport('lesson',1,1,true,15)}")
 assert len(last()['events'])==100 and p3.evaluate('straznikEvents().length')==100
 assert 'straznik' not in p3.evaluate('backup()').lower().replace('"csv"','')
 p3.evaluate("STRAZNIK_NAGRODY=null;home(2)");assert 'Nagrody Strażnika' not in p3.locator('main').inner_text()
 # Wyłączanie zadań ze słuchu: ustawienie i przycisk w trakcie lekcji
 L="Q.filter(function(q){return q[2]==='sluch'||q[2]==='rozumienie'}).length"
 page.goto(Path('index.html').resolve().as_uri())
 page.evaluate("course(1);start(0,0)");assert page.evaluate(L)>=2
 page.evaluate("P=Q.map(function(q){return q[2]}).indexOf('sluch');ask()")
 page.get_by_text('Nie mogę teraz słuchać',exact=False).click()
 assert page.evaluate(L)==0 and page.evaluate('mode')=='wpisz'
 page.evaluate("home(2)");page.get_by_text('Ustawienia').click();page.locator('[onclick="toggleListen()"]').click()
 assert page.evaluate('S.listen')==False and 'Wyłączone' in page.locator('main').inner_text()
 page.evaluate("course(1);start(0,4)");assert page.evaluate(L)==0 and page.evaluate('Q.length')==11 and 'jedenaście zadań bez' in page.locator('main').inner_text()
 page.evaluate("beginJump(2)");assert page.evaluate(L)==0 and page.evaluate('Q.length')==10
 page.evaluate("toggleListen();course(1);start(0,1)");assert page.evaluate('S.listen')==True and page.evaluate(L)>=2
 # Kursy z AI: ukryte do włączenia, OpenRouter i Claude API przez podstawione odpowiedzi, klucz poza kopią
 calls=[]
 CSVAI='```csv\nkurs;rozdzial;lekcja;teoria;typ;polecenie;odpowiedz;opcja2;opcja3\nKosmos;Planety;Słońce;"Słońce to gwiazda.";wybor;Czym jest Słońce?;gwiazdą;planetą;księżycem\nKosmos;Planety;Słońce;;wpisz;Najbliższa gwiazda Ziemi?;Słońce;;\n```'
 def ai_route(route):
  r=route.request;calls.append((r.method,r.url,r.headers,r.post_data))
  if 'openrouter.ai/api/v1/models' in r.url:route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'data':[{'id':'z/model'},{'id':'img/x','architecture':{'output_modalities':['image']}},{'id':'a/model'},{'id':'anthropic/claude-opus-5.5'},{'id':'openrouter/auto'}]}));return
  if 'api.anthropic.com/v1/models' in r.url:route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'data':[{'id':'claude-haiku-5-5'},{'id':'claude-opus-5-5'},{'id':'claude-sonnet-5-5'}]}));return
  if r.method=='OPTIONS':route.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'});return
  if 'openrouter' in r.url:route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'choices':[{'message':{'content':CSVAI}}]}));return
  body=json.loads(r.post_data)
  if 'zakazany' in body['messages'][0]['content']:route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'stop_reason':'refusal','content':[]}));return
  if r.headers.get('x-api-key')=='zly':route.fulfill(status=401,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'error':{'message':'invalid x-api-key'}}));return
  route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'stop_reason':'end_turn','content':[{'type':'text','text':CSVAI.replace('Kosmos','Kosmos C')}]}))
 page.route('https://openrouter.ai/**',ai_route);page.route('https://api.anthropic.com/**',ai_route)
 page.goto(Path('index.html').resolve().as_uri());page.evaluate('localStorage.removeItem("skokCSV");library=[]')
 page.evaluate('csvMenu()');assert page.locator('#aiKey').count()==0
 page.evaluate('settings()');page.locator('[onclick="toggleAI()"]').click();assert page.evaluate('S.ai')==True
 page.evaluate('csvMenu()')
 page.wait_for_function("document.getElementById('aiMsg').textContent.indexOf('Modele: 4')>=0")
 assert page.evaluate("[].map.call(document.querySelectorAll('#aiModel option'),function(o){return o.value}).join()")=='openrouter/auto,anthropic/claude-opus-5.5,a/model,z/model'
 page.evaluate("var c=JSON.parse(localStorage.skokAI);c.models={};localStorage.skokAI=JSON.stringify(c)")
 page.unroute('https://openrouter.ai/**');page.route('https://openrouter.ai/**',lambda r:r.abort())
 page.evaluate('csvMenu()');assert page.locator('#aiModel option').count()>=10,'bez internetu są popularne modele'
 page.unroute('https://openrouter.ai/**');page.route('https://openrouter.ai/**',ai_route);page.evaluate('csvMenu()')
 page.wait_for_function("document.querySelectorAll('#aiModel option').length===4")
 page.select_option('#aiModel','z/model');page.fill('#aiKey','sk-or-test');page.locator('#aiKey').dispatch_event('change');page.fill('#aiTopic','kosmos')
 page.get_by_text('Utwórz kurs',exact=True).click()
 page.wait_for_function("library.length===1")
 m,u,h,b=calls[-1];b=json.loads(b)
 assert u.endswith('/chat/completions') and h['authorization']=='Bearer sk-or-test' and b['model']=='z/model' and b['messages'][0]['role']=='system' and '"rozdzialy"' in b['messages'][0]['content'] and 'SPRAWDZIANU' not in b['messages'][0]['content']
 assert page.evaluate('S.c')==4 and 'Kosmos' in page.locator('main').inner_text()
 page.evaluate('csvMenu()');page.select_option('#aiP','claude')
 assert page.locator('#aiModel option').first.inner_text()=='claude-opus-5-5' and page.input_value('#aiKey')==''
 page.fill('#aiKey','zly');page.fill('#aiTopic','planety');page.get_by_text('Utwórz kurs',exact=True).click()
 page.wait_for_function("/401/.test(document.getElementById('aiMsg').textContent)")
 page.fill('#aiKey','sk-ant-test');page.fill('#aiTopic','zakazany temat');page.get_by_text('Utwórz kurs',exact=True).click()
 page.wait_for_function("/odmówił/.test(document.getElementById('aiMsg').textContent)")
 page.fill('#aiTopic','planety');page.fill('#aiCustom','claude-sonnet-5-5');page.get_by_text('Utwórz kurs',exact=True).click()
 page.wait_for_function("library.length===2")
 m,u,h,b=[c for c in calls if c[0]=='POST'][-1];b=json.loads(b)
 assert u.endswith('/v1/messages') and h['x-api-key']=='sk-ant-test' and h['anthropic-dangerous-direct-browser-access']=='true' and h['anthropic-beta']=='server-side-fallback-2026-07-01'
 assert b['model']=='claude-sonnet-5-5' and b['fallbacks']=='default' and 'temperature' not in b and 'thinking' not in b and b['system'].startswith('Jesteś doświadczonym nauczycielem') and b['max_tokens']==16000
 assert 'Kosmos C' in page.evaluate('JSON.stringify(library)')
 assert 'sk-ant-test' not in page.evaluate('backup()') and 'sk-or-test' not in page.evaluate('backup()') and 'sk-ant' not in page.evaluate('localStorage.skok1')
 # Odpowiedzi AI z błędami: CSV z brakującymi kolumnami i pustymi nazwami, JSON w bloku kodu, ucięty JSON
 bad='Oto kurs:\nkurs;rozdzial;lekcja;teoria;typ;polecenie;odpowiedz;opcja2;opcja3\nKosmos;Planety;Słońce;Słońce to gwiazda; jest gorące;wybor;Czym jest Słońce?;gwiazdą;planetą;księżycem\nKosmos;Planety;Słońce;;wpisz;Najbliższa gwiazda?;Słońce\n;;;;kolejnosc;Ułóż zdanie;Ziemia krąży wokół Słońca\n;;Księżyc;Księżyc krąży wokół Ziemi.;wybor;Wokół czego krąży Księżyc?;Ziemi;Ziemi\n'
 r=page.evaluate('(function(t){return aiParse(t)})',bad)
 ls=r[0][1][0][1]
 assert r[0][0]=='Kosmos' and len(ls)==2 and ls[0][1]=='Słońce to gwiazda; jest gorące' and [z[4] for z in ls[0][2]]==['wybor','wpisz','kolejnosc'] and ls[1][2][0][4]=='wpisz',r
 js={'kurs':'Ułamki','rozdzialy':[{'nazwa':'Podstawy','lekcje':[{'nazwa':'Co to ułamek','teoria':'Licznik i mianownik.','zadania':[{'typ':'wybór','polecenie':'1/2 to','odpowiedz':'połowa','bledne':['ćwierć','całość']},{'typ':'wpisz','polecenie':'Ile to 1/2 z 10?','odpowiedz':'5'},{'typ':'kolejnosc','polecenie':'Ułóż','odpowiedz':'Licznik jest nad kreską, a mianownik pod nią'}]}]}]}
 r=page.evaluate('(function(t){return aiParse(t)})','```json\n'+json.dumps(js,ensure_ascii=False)+'\n```')
 assert r[0][0]=='Ułamki' and [z[4] for z in r[0][1][0][1][0][2]]==['wybor','wpisz','kolejnosc'] and ',' not in r[0][1][0][1][0][2][2][1]
 full=json.dumps({'kurs':'X','rozdzialy':[{'nazwa':'R','lekcje':[{'nazwa':'L1','teoria':'T','zadania':[{'typ':'wpisz','polecenie':'Q%d'%k,'odpowiedz':'a%d'%k} for k in range(6)]},{'nazwa':'L2','teoria':'T','zadania':[{'typ':'wpisz','polecenie':'Q','odpowiedz':'a'}]}]}]})
 r=page.evaluate('(function(t){return aiParse(t)})',full[:full.index('L2')+3])
 assert len(r[0][1][0][1])==1 and len(r[0][1][0][1][0][2])==6,'ucięty JSON odzyskuje pełne lekcje'
 # Naucz się kompletnie na sprawdzian: prompt z zakresem, osobny tryb systemowy, większy limit, ponowienie po 400
 posts=[]
 def ex_route(route):
  r=route.request
  if r.method=='OPTIONS':route.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'});return
  if r.method=='GET':route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'data':[{'id':'z/model'}]}));return
  b=json.loads(r.post_data);posts.append(b)
  if b['max_tokens']>8000:route.fulfill(status=400,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'error':{'message':'max_tokens too large'}}));return
  route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'choices':[{'finish_reason':'stop','message':{'content':json.dumps(js,ensure_ascii=False).replace('Ułamki','Sprawdzian: Ułamki')}}]}))
 page.unroute('https://openrouter.ai/**');page.route('https://openrouter.ai/**',ex_route)
 page.evaluate('csvMenu()');page.select_option('#aiP','openrouter');page.fill('#aiKey','sk-or-test');page.locator('#aiKey').dispatch_event('change')
 assert not page.locator('#aiScope').is_visible()
 page.select_option('#aiGoal','exam');assert page.locator('#aiScope').is_visible()
 page.fill('#aiTopic','Matematyka: ułamki');page.fill('#aiScope','1. licznik i mianownik\n2. skracanie ułamków');page.get_by_text('Utwórz kurs',exact=True).click()
 page.wait_for_function("library.some(function(c){return c[0]==='Sprawdzian: Ułamki'})")
 assert [b['max_tokens'] for b in posts]==[32000,8000] and 'PRZYGOTOWANIE DO SPRAWDZIANU' in posts[0]['messages'][0]['content'] and 'skracanie ułamków' in posts[0]['messages'][1]['content'] and 'Sprawdzian próbny' in posts[0]['messages'][1]['content']
 page.evaluate('csvMenu()');assert page.input_value('#aiGoal')=='exam' and page.locator('#aiScope').is_visible()
 page.unroute('https://openrouter.ai/**');page.unroute('https://api.anthropic.com/**')
 print('Strażnik (zdarzenia, nagrody ok/limit/repeat, karta), Matematyka beta, migracja CSV, Literówka, moduły, przeskok wstecz, rytm i procent, zapis w pliku, kopia, pianino, wolna gra, poziom, audio, nowe zadania, ustawienia, test 7/10 i 8/10, zapis postępu, muzyka i CSV: OK')
 assert not errors,errors
