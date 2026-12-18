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
 page.get_by_role('switch').click()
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
 page.evaluate('start(0,0);begin();P=5;ask()')
 assert page.get_by_text('Zapisz to, co słyszysz').is_visible()
 assert 'Good morning' not in page.locator('main').inner_text()
 page.get_by_text('Odtwórz',exact=False).click()
 page.wait_for_function('dictation.currentTime>0.02')
 page.fill('#entry','good morning')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Brawo!').is_visible()
 assert page.evaluate('Object.keys(audioFiles).length')==300
 page.evaluate('home(0);goLesson(6,0)')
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
 assert not page.evaluate('unlocked(7)')
 page.evaluate('beginJump(6)')
 for n in range(10):page.evaluate('(' + solve + ')('+str(n>=2).lower()+')')
 assert page.get_by_text('8 / 10').is_visible()
 page.reload()
 assert page.evaluate('unlocked(7)&&isSkipped(6,0)')
 assert page.evaluate('!S.d["1-6-0"]')
 page.evaluate('course(1);goLesson(7,0)')
 assert page.get_by_text('Trenuj dopasowywanie').is_visible()
 page.evaluate('course(1);start(11,0);begin();P=3;ask()')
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
 page.evaluate("course(1);start(0,1);begin();P=4;ask()")
 assert page.evaluate('mode')=='wpisz'
 page.fill('#entry',page.evaluate('answerText').replace('a','e',1) if 'a' in page.evaluate('answerText') else page.evaluate('answerText')+'x')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Dobrze, ale jest literówka').is_visible()
 page.evaluate('ask()');page.fill('#entry','zupelnie co innego')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Poprawnie:',exact=False).first.is_visible() and not page.get_by_text('literówka').is_visible()
 # Moduły po 25 lekcji i przeskok, który zalicza też wcześniejsze rozdziały
 page.evaluate("localStorage.clear();S={c:1,x:0,d:{},days:{},errors:{},passed:{}};save();home(0)")
 assert page.locator('.module').count()==3 and 'moduł 3' in page.locator('main').inner_text().lower()
 assert page.locator('.module').first.inner_text().count('0 z 25')==1
 page.evaluate('beginJump(7)')
 for n in range(10):page.evaluate('(' + solve + ')(true)')
 assert page.evaluate('S.passed[0]&&S.passed[3]&&S.passed[6]&&S.passed[7]&&!S.passed[8]')
 page.evaluate('home(0)')
 assert '25 z 25' in page.locator('.module').first.inner_text()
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
 assert page.get_by_role('button',name='Zagraj we własnym tempie  →',exact=True).count()==11 and 'Gdy święci maszerują' in page.locator('main').inner_text()
 assert page.locator('.card .primary').first.inner_text().strip().endswith('W rytmie · na punkty')
 # Matematyka beta: moduł 25 lekcji, dokładne liczby bez tolerancji literówek
 page.evaluate("course(3)")
 assert page.locator('.module').count()==1 and '0 z 25' in page.locator('.module').inner_text() and 'beta' in page.locator('.hero').inner_text().lower()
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
 assert page.evaluate("S.c===4&&S.d['4-0-0']===1&&S.d['1-0-0']===1&&!S.d['3-0-0']&&S.errors['4-1-0']===1")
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
 print('Matematyka beta, migracja CSV, Literówka, moduły, przeskok wstecz, rytm i procent, zapis w pliku, kopia, pianino, wolna gra, poziom, audio, nowe zadania, ustawienia, test 7/10 i 8/10, zapis postępu, muzyka i CSV: OK')
 assert not errors,errors
