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
 assert page.locator('.tabs').inner_text()=='Angielski'
 page.get_by_text('Profil',exact=True).click()
 assert 'Jailbreak' not in page.locator('main').inner_text()
 page.get_by_text('Ustawienia').click()
 page.get_by_role('switch').click()
 page.get_by_text('Nauka',exact=True).click()
 assert page.get_by_role('button',name='Muzyka',exact=True).count()==1
 page.get_by_text('Muzyka',exact=True).click()
 page.get_by_text('Zagraj piosenkę').click()
 page.get_by_role('button',name='Zagraj  →').first.click()
 page.get_by_role('button',name='Zagraj  →').click()
 page.locator('.keys button').first.click()
 assert page.evaluate('P')==1
 assert page.evaluate("document.getElementById('track').style.transform")=='translateX(-48px)'
 assert page.evaluate("ctx.state")=='running'
 page.get_by_text('×',exact=True).click()
 page.evaluate("for(var n=0;n<7;n++)document.querySelector('.brand').click()")
 assert page.evaluate('S.c')==0
 page.reload()
 assert page.evaluate('S.secret&&S.alpha')
 page.get_by_text('Angielski',exact=True).click()
 page.evaluate('start(0,0);begin();P=5;ask()')
 assert page.get_by_text('Zapisz to, co słyszysz').is_visible()
 assert 'Good morning' not in page.locator('main').inner_text()
 page.get_by_text('Odtwórz',exact=False).click()
 page.wait_for_function('dictation.currentTime>0.02')
 page.fill('#entry','good morning')
 page.get_by_text('Sprawdź',exact=True).click()
 assert page.get_by_text('Brawo!').is_visible()
 assert page.evaluate('Object.keys(audioFiles).length')==240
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
 print('Audio, nowe zadania, ustawienia, test 7/10 i 8/10, zapis postępu, muzyka i CSV: OK')
 assert not errors,errors
