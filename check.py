from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=str(Path('chrome').resolve()),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844});p.on('pageerror',lambda e: print(e));p.goto(Path('index.html').resolve().as_uri())
 p.screenshot(path='screen.png');print(p.evaluate("document.body.innerText.slice(0,200)"))
 p.evaluate('''() => {document.body.innerHTML='<div style="width:180px;height:180px;background:#30286b;position:relative">'+art+'</div>';document.querySelector('svg').style.cssText='width:166px;max-width:166px;left:7px;top:11px'}''');p.screenshot(path='icon.png',clip=dict(x=0,y=0,width=180,height=180));p.reload()
 print(p.evaluate('''() => {var cnt=0;D.forEach(function(a,b){course(b);a.forEach(function(u,i){u[1].forEach(function(l,j){start(i,j);begin();var len=Q.length;for(var q=0;q<len;q++){cnt++;if(b==2){key(+Q[P],null);continue}if(b==1&&P%2){Q[P][0].split(' ').forEach(function(x){addWord(words.findIndex(function(y,z){return y==x&&chosen.indexOf(z)<0}))});checkWords()}else answer(options.indexOf(Q[P][1]),null);if(fails)throw Error('wrong');advance()}})})});return [cnt,S.x,Object.keys(S.d).length]}'''))
 p.reload();print(p.evaluate("S.x"));p.evaluate('course(0);start(0,0);begin();answer(options.indexOf(Q[0][2]),null);home(1)');assert p.locator('.lesson').count()==1
 for w in [320,768,1024]:
  p.set_viewport_size(dict(width=w,height=680));p.evaluate("home(0)");assert p.evaluate('document.body.scrollWidth')<=w
