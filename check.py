from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME',str(Path('../chrome').resolve())),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e: errors.append(str(e)));p.goto(Path('index.html').resolve().as_uri())
 print(errors);assert p.evaluate('S.c')==1
 p.screenshot(path='home.png')
 p.locator('.hero button').click();p.screenshot(path='lesson.png')
 p.get_by_text('Trenuj dopasowywanie').click()
 for n in range(5):p.locator('[onclick="pair(%d,this)"]'%n).click()
 p.get_by_text('Rozpocznij test').click()
 p.evaluate("course(2);playlist()");p.locator('.primary').first.click();p.locator('#listen').click();p.wait_for_timeout(150);assert p.evaluate('preview');p.locator('.primary').click();p.screenshot(path='song.png')
 print(p.evaluate('''() => {var cnt=0;D.forEach(function(a,b){course(b);a.forEach(function(u,i){u[1].forEach(function(l,j){start(i,j);begin();var len=Q.length;for(var q=0;q<len;q++){cnt++;if(b==2){key(+Q[P],null);continue}if(mode=='kolejnosc'){answerText.split(' ').forEach(function(x){addWord(words.findIndex(function(y,z){return y==x&&chosen.indexOf(z)<0}))});checkWords()}else if(mode=='wybor')answer(options.indexOf(Q[P][1]),null);else{document.getElementById('entry').value=answerText;typed()}if(fails)throw Error('wrong');advance()}})})});return [cnt,S.x,Object.keys(S.d).length]}'''))
 p.reload();assert p.evaluate('Object.keys(S.d).length')==116
 p.evaluate('course(0);start(0,0);begin();answer(options.indexOf(Q[0][2]),null);home(1)');assert p.locator('.lesson').count()==1
 for w in [320,768,1024]:
  p.set_viewport_size(dict(width=w,height=680));p.evaluate("home(0)");assert p.evaluate('document.body.scrollWidth')<=w
 for name in ['przyklad','kursy']:
  p.evaluate('csvMenu()');p.locator('#upload').set_input_files('Skok-'+name+'.csv');p.wait_for_function("document.getElementById('paste').value.length>0")
  p.locator('.primary').click();print(p.evaluate('names'),p.locator('.lesson').count())
  if p.locator('#msg').count():print(p.locator('#msg').inner_text())
 p.reload();assert p.evaluate('D.length')==6
 p.evaluate('course(3);start(0,0);begin();answer(options.indexOf("Hola"),null);advance();');assert p.evaluate('mode')=='kolejnosc'
 print(errors);assert not errors
