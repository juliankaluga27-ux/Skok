// Kursy z AI · eksperyment. Klucz API zostaje tylko w localStorage 'skokAI' (poza S, plikiem postępu i kopią).
var AI_SYSTEM=[
'Jesteś doświadczonym nauczycielem i autorem kursów do polskiej aplikacji Skok. Uczeń jest Polakiem i uczy się w krótkich lekcjach na telefonie.',
'',
'ODPOWIEDŹ',
'Zwróć WYŁĄCZNIE jeden obiekt JSON (bez komentarza, bez Markdown, bez bloku kodu) dokładnie w tym kształcie:',
'{"kurs":"Nazwa kursu","rozdzialy":[{"nazwa":"Nazwa rozdziału","lekcje":[{"nazwa":"Nazwa lekcji","teoria":"Wyjaśnienie","zadania":[',
' {"typ":"wybor","polecenie":"Pytanie","odpowiedz":"poprawna","bledne":["błędna 1","błędna 2"]},',
' {"typ":"wpisz","polecenie":"Pytanie","odpowiedz":"krótka odpowiedź"},',
' {"typ":"kolejnosc","polecenie":"Zdanie lub opis","odpowiedz":"zdanie do ułożenia ze słów"}',
']}]}]}',
'Używaj tylko podwójnych cudzysłowów JSON. Cudzysłów w tekście zapisz jako \\", a nową linię jako \\n. Nie dodawaj innych pól.',
'',
'TYPY ZADAŃ',
'- wybor: pytanie z jedną poprawną odpowiedzią i DOKŁADNIE dwiema błędnymi w "bledne". Błędne odpowiedzi są wiarygodne, podobnej długości i formy co poprawna, i na pewno niepoprawne. Wszystkie trzy różne.',
'- wpisz: odpowiedź to 1–3 słowa albo liczba, z jedną oczywistą pisownią. Nie pytaj o rzeczy, na które da się poprawnie odpowiedzieć na kilka sposobów.',
'- kolejnosc: "odpowiedz" to zdanie z 3–9 słów, które uczeń ułoży z rozsypanych słów. "polecenie" mówi, co ułożyć (np. tłumaczenie po polsku albo opis faktu). Bez przecinków w zdaniu do ułożenia.',
'',
'ZASADY',
'- Teoria każdej lekcji: 2–6 krótkich zdań po polsku z całą wiedzą potrzebną do zadań. Przykłady w nowych liniach (\\n), w językach obcych w postaci "obce — polskie".',
'- Każda lekcja ma 6–8 zadań i miesza wszystkie trzy typy. Zadanie sprawdza tylko to, co jest w teorii tej lub wcześniejszej lekcji.',
'- Od łatwych do trudniejszych. Nie powtarzaj zadań i nie zdradzaj odpowiedzi w poleceniu.',
'- Fakty, daty, wzory i pisownia muszą być prawdziwe. Jeśli nie masz pewności, pomiń ten fakt.',
'- Polszczyzna poprawna i naturalna. Treść odpowiednia dla dzieci: bez danych osobowych, treści dla dorosłych i niebezpiecznych instrukcji.',
'- Nazwy krótkie: kurs do 40 znaków, rozdział i lekcja do 30 znaków.'
].join('\n');
var AI_EXAM=[
'',
'TRYB: PRZYGOTOWANIE DO SPRAWDZIANU',
'Uczeń chce opanować CAŁY zakres sprawdzianu. Najpierw ustal wszystkie zagadnienia z zakresu (definicje, fakty, daty, wzory, słówka, reguły, typowe zadania) i rozdziel je między lekcje tak, aby każde zagadnienie miało teorię i co najmniej dwa zadania.',
'Nie dodawaj materiału spoza zakresu. Gdy uczeń podał notatki, opieraj się na nich i zachowaj ich terminologię.',
'Ostatni rozdział nazwij "Sprawdzian próbny": 2 lekcje po 8 zadań przekrojowo z całego zakresu, w stylu szkolnego sprawdzianu. Teoria tych lekcji to krótka ściąga najważniejszych punktów.'
].join('\n');
var AI_CLAUDE=['claude-opus-5-5','claude-sonnet-5-5','claude-haiku-5-5'];
// Popularne modele OpenRouter na start (przed wczytaniem pełnej listy) i na górze pełnej listy
var AI_OPENROUTER=['openrouter/auto','anthropic/claude-opus-5.5','anthropic/claude-sonnet-5.5','anthropic/claude-haiku-5.5','openai/gpt-6.2-astra','deepseek/deepseek-v4-pro','deepseek/deepseek-v4-flash','qwen/qwen4-max','mistralai/mistral-large-4-0','meta-llama/llama-4-maverick','x-ai/grok-4.7','openrouter/free','z-ai/glm-5.3:free'];
function aiDefaults(p){return p==='claude'?AI_CLAUDE:AI_OPENROUTER}
function aiOrder(p,ids){var top=aiDefaults(p).filter(function(m){return ids.indexOf(m)>=0}),rest=ids.filter(function(m){return top.indexOf(m)<0}).sort();return top.concat(rest)}
function aiConf(){var c={};try{c=JSON.parse(localStorage.getItem('skokAI'))||{}}catch(e){}c.p=c.p==='claude'?'claude':'openrouter';c.keys=c.keys||{};c.model=c.model||{};c.models=c.models||{};c.at=c.at||{};c.custom=c.custom||{};return c}
function aiStore(c){try{localStorage.setItem('skokAI',JSON.stringify(c))}catch(e){}}
function aiField(id){var el=document.getElementById(id);return el?el.value:''}
function aiKeep(){var c=aiConf();c.p=aiField('aiP')==='claude'?'claude':'openrouter';
 if(document.getElementById('aiKey'))c.keys[c.p]=aiField('aiKey').replace(/\s+/g,'');
 if(document.getElementById('aiModel'))c.model[c.p]=aiField('aiModel');if(document.getElementById('aiCustom'))c.custom[c.p]=aiField('aiCustom').replace(/\s+/g,'');aiStore(c);return c}
function aiSwitch(){var c=aiConf();c.keys[c.p]=aiField('aiKey').replace(/\s+/g,'');c.model[c.p]=aiField('aiModel');c.custom[c.p]=aiField('aiCustom').replace(/\s+/g,'');c.p=aiField('aiP')==='claude'?'claude':'openrouter';aiStore(c);csvMenu()}
function aiGoalView(){var e=aiField('aiGoal')==='exam',c=aiConf();c.exam=e;aiStore(c);var b=document.getElementById('aiScopeBox');if(b)b.style.display=e?'':'none'}
function aiCard(){
 var c=aiConf(),list=c.models[c.p]||aiDefaults(c.p),cur=c.model[c.p]||list[0];
 if(list.indexOf(cur)<0)cur=list[0];
 function opt(v,t,s){return '<option value="'+escapeText(v)+'"'+(s?' selected':'')+'>'+escapeText(t)+'</option>'}
 return '<div class="card"><h3>Utwórz kurs z AI · eksperyment</h3><p class="muted">Klucz zostaje tylko na tym urządzeniu. Temat trafia bezpośrednio do wybranego dostawcy, a koszt nalicza Twoje konto u niego.</p>'+
 '<label>Dostawca<select id="aiP" onchange="aiSwitch()">'+opt('openrouter','OpenRouter · wszystkie modele',c.p==='openrouter')+opt('claude','Claude API (Anthropic)',c.p==='claude')+'</select></label>'+
 '<label>Klucz API<input id="aiKey" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="'+(c.p==='claude'?'sk-ant-…':'sk-or-…')+'" value="'+escapeText(c.keys[c.p]||'')+'" onchange="aiKeep();aiAutoModels()"></label>'+
 '<label>Model<select id="aiModel" onchange="aiKeep()">'+aiOptions(list,cur)+'</select></label>'+'<div>'+btn('Odśwież listę modeli','aiModels()','bare')+'</div>'+
 '<label>Inny model (ID, opcjonalnie)<input id="aiCustom" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="'+(c.p==='claude'?'np. claude-opus-5-5':'np. google/gemini-4-carbon')+'" value="'+escapeText(c.custom[c.p]||'')+'" onchange="aiKeep()"></label>'+
 '<label>Cel<select id="aiGoal" onchange="aiGoalView()">'+opt('topic','Nowy temat do nauki',!c.exam)+opt('exam','Naucz się kompletnie na sprawdzian',!!c.exam)+'</select></label>'+
 '<label>Temat kursu<input id="aiTopic" maxlength="200" placeholder="np. hiszpański w podróży, biologia: układ krwionośny"></label>'+
 '<label id="aiScopeBox"'+(c.exam?'':' style="display:none"')+'>Zakres sprawdzianu (opcjonalnie)<textarea id="aiScope" rows="5" maxlength="8000" placeholder="Wklej zagadnienia od nauczyciela, notatki albo spis tematów z podręcznika. Bez danych osobowych."></textarea></label>'+
 '<label>Poziom<select id="aiLevel">'+['Pre A1 · zupełny start','A1 · początkujący','A2 · podstawowy','B1 · średni','Dla dzieci 7–10 lat','Szkoła podstawowa','Liceum'].map(function(l,i){return opt(l,l,i===1)}).join('')+'</select></label>'+
 '<label>Rozmiar<select id="aiSize">'+opt('1','1 rozdział · 4 lekcje',true)+opt('2','2 rozdziały · 8 lekcji')+opt('3','3 rozdziały · 12 lekcji')+opt('4','4 rozdziały · 16 lekcji')+'</select></label>'+
 '<div id="aiMsg" role="status"></div>'+btn('Utwórz kurs','aiMake()','primary')+'</div>';
}
function aiXHR(method,url,headers,body,done,timeout){
 var x=new XMLHttpRequest();x.open(method,url,true);x.timeout=timeout||300000;
 for(var h in headers)if(headers.hasOwnProperty(h))x.setRequestHeader(h,headers[h]);
 x.onload=function(){var j=null;try{j=JSON.parse(x.responseText)}catch(e){}done(x.status,j)};
 x.onerror=function(){done(0,null)};x.ontimeout=function(){done(-1,null)};
 x.send(body?JSON.stringify(body):null);return x
}
function aiClaudeHeaders(key){return {'x-api-key':key,'anthropic-version':'2026-10-21','anthropic-dangerous-direct-browser-access':'true','content-type':'application/json'}}
function aiError(status,j){
 var m=j&&j.error&&(j.error.message||j.error)||'';if(typeof m!=='string')m='';
 if(status===0)return 'Brak połączenia z dostawcą. Sprawdź internet.';
 if(status===-1)return 'Dostawca nie odpowiedział na czas. Spróbuj mniejszego kursu lub innego modelu.';
 if(status===401||status===403)return 'Klucz API nie działa ('+status+'). Sprawdź, czy jest poprawny i aktywny.';
 if(status===402)return 'Brak środków na koncie u dostawcy.';
 if(status===429)return 'Za dużo zapytań. Poczekaj chwilę i spróbuj ponownie.';
 return 'Błąd dostawcy ('+status+')'+(m?': '+m.slice(0,200):'.')
}
function aiOptions(list,cur){return list.map(function(m){return '<option value="'+escapeText(m)+'"'+(m===cur?' selected':'')+'>'+escapeText(m)+'</option>'}).join('')}
// Lista modeli wczytuje się sama, gdy jej nie ma albo ma ponad tydzień (OpenRouter bez klucza, Claude z kluczem)
function aiAutoModels(){var c=aiConf();if(!S.ai||!document.getElementById('aiModel'))return;
 if((!c.models[c.p]||Date.now()-(c.at[c.p]||0)>6048e5)&&(c.p==='openrouter'||c.keys.claude))aiModels(true)}
function aiModels(quiet){
 var c=aiKeep(),msg=document.getElementById('aiMsg');if(!quiet||!msg.textContent)msg.textContent='Wczytuję modele…';
 function got(list){if(!list.length){msg.textContent='Dostawca nie zwrócił modeli.';return}var now=aiConf();now.models[c.p]=list=aiOrder(c.p,list);now.at[c.p]=Date.now();aiStore(now);
  var sel=document.getElementById('aiModel');if(sel&&aiConf().p===c.p){var cur=sel.value;sel.innerHTML=aiOptions(list,list.indexOf(cur)>=0?cur:list[0])}var m=document.getElementById('aiMsg');if(m)m.textContent='Modele: '+list.length+'.'}
 if(c.p==='claude'){
  if(!c.keys.claude){msg.textContent='Najpierw wpisz klucz API.';return}
  aiXHR('GET','https://api.anthropic.com/v1/models?limit=100',aiClaudeHeaders(c.keys.claude),null,function(s,j){
   if(s!==200||!j||!j.data){msg.textContent=aiError(s,j);return}
   got(j.data.map(function(m){return m.id}))},30000)
 }else aiXHR('GET','https://openrouter.ai/api/v1/models',{},null,function(s,j){
   if(s!==200||!j||!j.data){msg.textContent=aiError(s,j);return}
   got(j.data.filter(function(m){var o=m.architecture&&m.architecture.output_modalities;return !o||o.indexOf('text')>=0}).map(function(m){return m.id}))},30000)
}
function aiPrompt(topic,level,size,exam,scope){
 var t='Temat: '+topic+'\nPoziom ucznia: '+level+'\n';
 if(exam)t+='Cel: przygotowanie do sprawdzianu z całego zakresu.\nRozmiar: '+size+' '+(size==1?'rozdział':'rozdziały')+' z materiałem (po 4 lekcje) i na końcu rozdział "Sprawdzian próbny".\n'+(scope?'Zakres i notatki ucznia (między znacznikami):\n[ZAKRES]\n'+scope+'\n[/ZAKRES]\n':'Zakres: typowy szkolny zakres tego tematu dla podanego poziomu.\n');
 else t+='Rozmiar: '+size+' '+(size==1?'rozdział':'rozdziały')+', w każdym 4 lekcje po 6–8 zadań.\n';
 return t+'Nazwa kursu: krótka, po polsku'+(exam?', zaczyna się od "Sprawdzian: "':'')+'.'
}
// Poprawianie odpowiedzi modelu: JSON (także ucięty) albo CSV z brakującymi lub nadmiarowymi kolumnami
function aiStr(v){return v==null?'':String(v).replace(/[<>]/g,'').replace(/\r/g,'').trim()}
function aiType(t){t=aiStr(t).toLowerCase().replace(/ó/g,'o').replace(/ś/g,'s').replace(/ć/g,'c').replace(/ł/g,'l');return t.indexOf('wyb')===0||t==='choice'?'wybor':t.indexOf('kolej')===0||t==='order'?'kolejnosc':t.indexOf('wpis')===0||t==='input'?'wpisz':''}
function aiTask(z){
 if(!z)return null;var q=aiStr(z.polecenie||z.pytanie||z.question),a=aiStr(z.odpowiedz||z['odpowiedź']||z.answer).replace(/\s+/g,' '),t=aiType(z.typ||z.type),w=z.bledne||z['błędne']||z.wrong||[z.opcja2,z.opcja3];
 if(!q||!a)return null;if(!(w instanceof Array))w=[w];
 var seen=[a.toLowerCase()];w=w.map(aiStr).filter(function(x){var k=x.toLowerCase();if(!x||seen.indexOf(k)>=0)return false;seen.push(k);return true}).slice(0,2);
 var n=a.split(' ').length;
 if(t==='wybor'&&w.length<2)t='';if(t==='kolejnosc'&&(n<2||n>12))t='';if(t==='wpisz'&&a.length>40)t='';
 if(!t)t=w.length===2?'wybor':n>=3&&n<=12?'kolejnosc':a.length<=40?'wpisz':'';
 if(!t)return null;if(t==='kolejnosc')a=a.replace(/[,;:]/g,'').replace(/\s+/g,' ');
 return [q,a,t==='wybor'?w[0]:'',t==='wybor'?w[1]:'',t]
}
function aiBuild(o){
 var name=aiStr(o&&(o.kurs||o.nazwa||o.course))||'Kurs z AI',units=[],count=0,ch=o&&(o.rozdzialy||o['rozdziały']||o.chapters)||[];
 ch.forEach(function(r,i){var ls=[];(r&&(r.lekcje||r.lessons)||[]).forEach(function(l,j){
  var ts=[];(l&&(l.zadania||l.tasks)||[]).forEach(function(z){var t=aiTask(z);if(t&&count<1500){ts.push(t);count++}});
  if(ts.length)ls.push([aiStr(l.nazwa||l.name).slice(0,60)||'Lekcja '+(j+1),aiStr(l.teoria||l.theory)||'Przeczytaj polecenia i rozwiąż zadania.',ts])});
  if(ls.length)units.push([aiStr(r.nazwa||r.name).slice(0,60)||'Rozdział '+(i+1),ls])});
 if(!count)throw Error('Model nie zwrócił żadnego poprawnego zadania.');
 return [[name.slice(0,60),units]]
}
function aiJSON(t){
 var a=t.indexOf('{');if(a<0)return null;t=t.slice(a);
 try{return JSON.parse(t.slice(0,t.lastIndexOf('}')+1))}catch(e){}
 // Ucięta odpowiedź: wróć do ostatniego zamkniętego obiektu i domknij nawiasy
 var stack=[],str=false,esc=false,cuts=[];
 for(var i=0;i<t.length;i++){var c=t.charAt(i);
  if(str){if(esc)esc=false;else if(c==='\\')esc=true;else if(c==='"')str=false;continue}
  if(c==='"')str=true;else if(c==='{'||c==='[')stack.push(c);else if(c==='}'||c===']'){stack.pop();if(c==='}')cuts.push([i,stack.slice()])}}
 for(var k=cuts.length-1;k>=0&&k>=cuts.length-80;k--){var s=t.slice(0,cuts[k][0]+1),st=cuts[k][1];
  for(var m=st.length-1;m>=0;m--)s+=st[m]==='{'?'}':']';
  try{return JSON.parse(s.replace(/,\s*([}\]])/g,'$1'))}catch(e){}}
 return null
}
function aiCSV(t){
 var low=t.toLowerCase(),i=low.indexOf('kurs;rozdzial;lekcja');if(i<0)i=low.indexOf('kurs,rozdzial,lekcja');if(i<0)return null;
 var raw=t.slice(i),delim=raw.split('\n')[0].indexOf(';')>=0?';':',',rows=[],r=[],f='',quote=false;
 for(var k=0;k<=raw.length;k++){var c=raw.charAt(k)||'\n';
  if(c=='"'){if(quote&&raw.charAt(k+1)=='"'){f+='"';k++}else quote=!quote}
  else if(!quote&&(c==delim||c=='\n')){r.push(f.trim());f='';if(c=='\n'){if(r.join(''))rows.push(r);r=[]}}else f+=c}
 rows.shift();var o={kurs:'',rozdzialy:[]},last=['','',''],R=null,L=null;
 rows.forEach(function(a){
  var ti=-1;for(var n=3;n<a.length;n++)if(aiType(a[n])&&a[n].length<12){ti=n;break}if(ti<0)return;
  for(var h=0;h<3;h++)last[h]=a[h]||last[h];
  if(!o.kurs)o.kurs=last[0];
  if(!R||R.nazwa!==last[1]){R={nazwa:last[1],lekcje:[]};o.rozdzialy.push(R);L=null}
  if(!L||L.nazwa!==last[2]){L={nazwa:last[2],teoria:'',zadania:[]};R.lekcje.push(L)}
  if(!L.teoria)L.teoria=a.slice(3,ti).filter(Boolean).join('; ');
  var rest=a.slice(ti+1);L.zadania.push({typ:a[ti],polecenie:rest[0],odpowiedz:rest[1],bledne:rest.slice(2)})});
 return o.rozdzialy.length?o:null
}
function aiParse(text){
 var t=String(text||'').replace(/^\uFEFF/,'').replace(/<think>[\s\S]*?<\/think>/g,'').replace(/```[a-z]*\n?/gi,'');
 var o=aiCSV(t)||aiJSON(t);if(!o)throw Error('Odpowiedź nie zawiera kursu w oczekiwanym formacie.');
 return aiBuild(o)
}
var aiBusy=null;
function aiMake(){
 var c=aiKeep(),msg=document.getElementById('aiMsg'),topic=aiField('aiTopic').replace(/\s+/g,' ').trim(),key=c.keys[c.p],model=c.custom[c.p]||c.model[c.p]||aiDefaults(c.p)[0];
 if(aiBusy){msg.textContent='Kurs już powstaje…';return}
 if(!key){msg.textContent='Wpisz klucz API.';return}
 if(topic.length<3){msg.textContent='Wpisz temat kursu.';return}
 var exam=aiField('aiGoal')==='exam',size=+aiField('aiSize')||1,user=aiPrompt(topic,aiField('aiLevel'),size,exam,aiField('aiScope').replace(/\r/g,'').trim().slice(0,8000)),system=AI_SYSTEM+(exam?'\n'+AI_EXAM:''),limit=exam||size>2?32000:16000;
 msg.textContent=exam?'Tworzę kurs na sprawdzian z całego zakresu. To może potrwać 2–5 minut…':'Tworzę kurs. To może potrwać 1–3 minuty…';
 function done(text,cut){aiBusy=null;
  try{var items=aiParse(text)}catch(e){var el=document.getElementById('paste');if(el)el.value=String(text||'').slice(0,900000);
   var m=document.getElementById('aiMsg');if(m)m.textContent='Nie udało się odczytać kursu od AI: '+(e.message||'')+(cut?' Odpowiedź była za długa i została ucięta, wybierz mniejszy rozmiar.':' Spróbuj ponownie albo wybierz inny model.');return}
  addCourses(items)}
 function fail(t){aiBusy=null;var m=document.getElementById('aiMsg');if(m)m.textContent=t}
 if(c.p==='claude'){
  var h=aiClaudeHeaders(key);h['anthropic-beta']='server-side-fallback-2026-07-01';
  aiBusy=aiXHR('POST','https://api.anthropic.com/v1/messages',h,{model:model,max_tokens:limit,system:system,fallbacks:'default',messages:[{role:'user',content:user}]},function(s,j){
   if(s!==200||!j)return fail(aiError(s,j));
   if(j.stop_reason==='refusal')return fail('Model odmówił utworzenia kursu na ten temat. Zmień temat.');
   done((j.content||[]).filter(function(b){return b.type==='text'}).map(function(b){return b.text}).join(''),j.stop_reason==='max_tokens')},600000)
 }else{
  // Część darmowych modeli ma mniejszy limit odpowiedzi: przy błędzie 400 ponów raz z 8000 tokenów
  var send=function(lim){aiBusy=aiXHR('POST','https://openrouter.ai/api/v1/chat/completions',{'Authorization':'Bearer '+key,'Content-Type':'application/json','X-Title':'Skok'},{model:model,max_tokens:lim,messages:[{role:'system',content:system},{role:'user',content:user}]},function(s,j){
   if(s===400&&lim>8000)return send(8000);
   if(s!==200||!j)return fail(aiError(s,j));
   if(j.error)return fail(aiError(j.error.code||s,j));
   var ch=j.choices&&j.choices[0],t=ch&&ch.message&&ch.message.content;
   if(typeof t!=='string'||!t)return fail('Model nie zwrócił treści. Spróbuj innego modelu.');
   done(t,ch.finish_reason==='length')},600000)};send(limit)
 }
}
function toggleAI(){S.ai=!S.ai;save();settings()}
