# Powtórki błędów: terminy 1, 3 i 7 dni, wszystkie kursy, zapis i stare dane
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
URL=Path('index.html').resolve().as_uri()
DAY="Date=(function(R){var off=0;function F(a,b,c,d,e,f,g){if(!arguments.length)return new R(R.now()+off);return arguments.length===1?new R(a):new R(a,b,c||1,d||0,e||0,f||0,g||0)}F.now=function(){return R.now()+off};F.UTC=R.UTC;F.skip=function(n){off+=n*864e5};return F})(Date);"
SOLVE="""function(ok){
 if(S.c===2){key(ok?+Q[P]:(+Q[P]+1)%8,null);return}
 if(mode==='wybor'||mode==='slowo'||mode==='rozumienie')answer(ok?options.indexOf(answerText):options.findIndex(function(o){return o!==answerText}),null);
 else if(mode==='kolejnosc')feedback(ok,'');
 else{document.getElementById('entry').value=ok?answerText:'zupełnie źle 99';typed()}
 if(ok)advance()}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':320,'height':650});errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.add_init_script(DAY);page.goto(URL)
 ev=page.evaluate
 def solve(ok):ev('('+SOLVE+')(%s)'%str(ok).lower())
 def text():return page.locator('main').inner_text()
 def reset():ev("localStorage.clear();S={c:1,x:0,d:{},days:{},errors:{},passed:{},v2:true,v35:true,v37:true};library=[];refresh();save();home(1)")
 reset();assert 'Nie masz zadań do powtórki' in text() and page.locator('.badge').count()==0
 # Każdy rodzaj zadania z angielskiego po błędzie wraca w tej samej formie
 for p in range(11):ev('start(5,4);begin();P=%d;ask()'%p);solve(False)
 modes=set(ev("reviewList().map(function(r){return r.m})"));assert {'wybor','kolejnosc','luka','sluch','rozumienie'}<=modes,modes
 n=ev('reviewList().length');assert ev('dueReviews().length')==0
 ev('home(1)');assert 'Następna powtórka jutro' in text()
 page.reload();assert ev('reviewList().length')==n
 ev('Date.skip(1);home(0)');assert page.locator('.badge').inner_text()==str(n)
 ev('home(1)');page.get_by_text('Zacznij powtórkę').click()
 x=ev('S.x')
 for p in range(n):
  m=ev('mode');assert m==ev('reviewSet[P].m')
  if m in('wybor','slowo','rozumienie'):assert ev('options.length===3&&options.indexOf(answerText)>=0')
  if m=='sluch':assert ev('!!audioFiles[Q[P][0]]')
  solve(True)
 assert 'POWTÓRKA UKOŃCZONA' in text().upper() and ev('S.x')==x+n
 # 1, 3, 7 dni i koniec
 reset();ev('start(5,0);begin()');solve(False);ev('home(1)')
 for wait in (1,3,7):
  if wait>1:ev('Date.skip(%d)'%(wait-1));assert ev('dueReviews().length')==0;ev('Date.skip(1)')
  else:ev('Date.skip(1)')
  assert ev('dueReviews().length')==1;ev('startReview()');solve(True)
 assert ev('reviewList().length')==0
 # Pomyłka w powtórce cofa do początku, a poprawka w tej samej próbie nie awansuje
 ev('start(5,0);begin()');solve(False);ev('home(1);Date.skip(1);startReview()');solve(True)
 ev('home(1);Date.skip(3);S.errors={};startReview()');solve(False);ev('ask()');solve(True)
 assert 'wrócą jutro' in text() and ev('var r=reviewList()[0];r.s===0&&r.d===today()+1&&Object.keys(S.errors).length===0')
 ev('home(1);Date.skip(-30)');assert ev('dueReviews().length')==1,'cofnięty zegar'
 # Wszystkie kursy razem, a kurs użytkownika zostaje ten sam; przerwanie też go przywraca
 reset()
 ev("library=[['Test',[['R',[['L','T',[['Pytanie <b>','a','b','c','wybor'],['Ile?','dwa','','','wpisz']]]]]]]];refresh()")
 ev('course(4);start(0,0);begin()');solve(False);ev('P=1;ask()');solve(False)
 ev('course(3);start(3,3);begin();P=1;ask()');solve(False)
 for i in range(3):ev('course(2);start(%d,1);begin()'%i);solve(False)
 ev('course(2);start(4,4);begin()');solve(False)
 ev('S.secret=true;course(0);start(0,0);begin()');solve(False)
 ev('course(1);start(7,2);begin()');solve(False)
 assert sorted(ev('reviewList().map(function(r){return r.c})'))==[0,1,2,2,2,3,4,4]
 ev('course(3);Date.skip(1);home(1);startReview();home(1)');assert ev('S.c')==3 and ev('dueReviews().length')==8
 ev('S.math=false;S.secret=false');assert ev('dueReviews().length')==6
 ev('S.math=true;S.secret=true;S.c=3;startReview()')
 page.screenshot(path=os.getenv('SHOT','/tmp/skok-powtorka.png'))
 for k in range(8):assert 'POWTÓRKA' in text().upper();solve(True)
 assert ev('S.c')==3 and ev('dueReviews().length')==0 and ev('reviewList().every(function(r){return r.s===1&&r.d===today()+3})')
 # Kopia postępu zachowuje powtórki, zadanie usunięte z kursu jest pomijane
 assert 'rev' in ev('JSON.parse(backup()).state')
 ev("library=[];refresh();home(1)");assert ev('reviewList().length')==6
 # Najwyżej 20 zadań naraz i ciąg dalszy
 reset();ev("for(var k=0;k<25;k++)addReview({c:1,a:D[1][k][1][0][2][0].slice(0,2),m:'wybor'});Date.skip(1);home(1)")
 assert '25 zadań' in text();page.screenshot(path=os.getenv('SHOT2','/tmp/skok-powtorki.png'));page.get_by_text('Zacznij powtórkę').click()
 for k in range(20):solve(True)
 assert 'Powtarzaj dalej · 5 zadań' in text()
 # Test na przeskoczenie: błędy wchodzą do powtórek dopiero po zaliczeniu; wyłączony słuch zamienia zadania
 for bad in (3,2):
  reset();ev('beginJump(6)')
  for k in range(10):
   solve(k>=bad)
   if k<bad:ev('advance()')
  assert ev('reviewList().length')==(0 if bad==3 else 2)
 reset();ev("addReview({c:1,a:D[1][5][1][0][2][0].slice(0,2),m:'sluch'});Date.skip(1);S.listen=false;startReview()");assert ev('mode')=='wpisz'
 # Zwykła lekcja po przerwanej powtórce kończy się zwyczajnie
 ev('home(1);course(1);start(5,0);begin();fails=0;miss={};finish()');assert ev("S.d['1-5-0']")==1
 assert [ev('taskWord(%d)'%k) for k in(1,3,5,12,22)]==['1 zadanie','3 zadania','5 zadań','12 zadań','22 zadania']
 assert not errors,errors
 print('Powtórki błędów: OK')
