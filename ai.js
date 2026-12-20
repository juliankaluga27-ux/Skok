// Kursy z AI · eksperyment. Klucz API zostaje tylko w localStorage 'skokAI' (poza S, plikiem postępu i kopią).
var AI_SYSTEM=[
'Jesteś autorem krótkich kursów do polskiej aplikacji Skok. Uczeń jest Polakiem i uczy się w małych krokach na telefonie.',
'Odpowiadasz WYŁĄCZNIE plikiem CSV, bez komentarza, bez nagłówków Markdown i bez bloku kodu.',
'',
'FORMAT',
'Pierwszy wiersz to dokładnie: kurs;rozdzial;lekcja;teoria;typ;polecenie;odpowiedz;opcja2;opcja3',
'Każdy kolejny wiersz to jedno zadanie z dokładnie 9 polami rozdzielonymi średnikiem.',
'Pole ze średnikiem, cudzysłowem lub nową linią ujmij w cudzysłów, a cudzysłów w środku zapisz podwójnie ("").',
'kurs: ta sama nazwa kursu w każdym wierszu. rozdzial: nazwa rozdziału. lekcja: nazwa lekcji.',
'teoria: wypełnij tylko w PIERWSZYM wierszu każdej lekcji (2–5 krótkich zdań po polsku, może zawierać przykłady w nowych liniach w postaci "obce — polskie"). W pozostałych wierszach lekcji zostaw puste.',
'typ: jedno z: wybor, wpisz, kolejnosc.',
'- wybor: polecenie to pytanie, odpowiedz to poprawna odpowiedź, opcja2 i opcja3 to dwie błędne, wiarygodne odpowiedzi. Wszystkie trzy muszą się różnić.',
'- wpisz: polecenie to pytanie lub zdanie do przetłumaczenia, odpowiedz to krótka odpowiedź do wpisania (najlepiej 1–4 słowa, jedna oczywista forma). opcja2 i opcja3 puste.',
'- kolejnosc: polecenie to zdanie po polsku, odpowiedz to zdanie docelowe (3–8 słów), które uczeń ułoży z rozsypanych słów. opcja2 i opcja3 puste.',
'',
'ZASADY',
'- Polecenia, teoria i wyjaśnienia po polsku, poprawne i naturalne. Treść merytoryczna musi być prawdziwa i sprawdzona.',
'- Każda lekcja ma 5–8 zadań i miesza wszystkie trzy typy. Zadania w lekcji ćwiczą to, co jest w jej teorii.',
'- Przechodź od łatwego do trudniejszego, nie powtarzaj tych samych zadań i nie zdradzaj odpowiedzi w poleceniu.',
'- Nie używaj danych osobowych, treści dla dorosłych ani niebezpiecznych instrukcji. Kurs ma być odpowiedni dla dzieci.',
'- Łącznie najwyżej 1500 wierszy.'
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
function aiCard(){
 var c=aiConf(),list=c.models[c.p]||aiDefaults(c.p),cur=c.model[c.p]||list[0];
 if(list.indexOf(cur)<0)cur=list[0];
 function opt(v,t,s){return '<option value="'+escapeText(v)+'"'+(s?' selected':'')+'>'+escapeText(t)+'</option>'}
 return '<div class="card"><h3>Utwórz kurs z AI · eksperyment</h3><p class="muted">Klucz zostaje tylko na tym urządzeniu. Temat trafia bezpośrednio do wybranego dostawcy, a koszt nalicza Twoje konto u niego.</p>'+
 '<label>Dostawca<select id="aiP" onchange="aiSwitch()">'+opt('openrouter','OpenRouter · wszystkie modele',c.p==='openrouter')+opt('claude','Claude API (Anthropic)',c.p==='claude')+'</select></label>'+
 '<label>Klucz API<input id="aiKey" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="'+(c.p==='claude'?'sk-ant-…':'sk-or-…')+'" value="'+escapeText(c.keys[c.p]||'')+'" onchange="aiKeep();aiAutoModels()"></label>'+
 '<label>Model<select id="aiModel" onchange="aiKeep()">'+aiOptions(list,cur)+'</select></label>'+'<div>'+btn('Odśwież listę modeli','aiModels()','bare')+'</div>'+
 '<label>Inny model (ID, opcjonalnie)<input id="aiCustom" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="'+(c.p==='claude'?'np. claude-opus-5-5':'np. google/gemini-4-carbon')+'" value="'+escapeText(c.custom[c.p]||'')+'" onchange="aiKeep()"></label>'+
 '<label>Temat kursu<input id="aiTopic" maxlength="200" placeholder="np. hiszpański w podróży, układ słoneczny"></label>'+
 '<label>Poziom<select id="aiLevel">'+['Pre A1 · zupełny start','A1 · początkujący','A2 · podstawowy','B1 · średni','Dla dzieci 7–10 lat','Szkoła podstawowa','Liceum'].map(function(l,i){return opt(l,l,i===1)}).join('')+'</select></label>'+
 '<label>Rozmiar<select id="aiSize">'+opt('1','1 rozdział · 4 lekcje',true)+opt('2','2 rozdziały · 8 lekcji')+opt('3','3 rozdziały · 12 lekcji')+'</select></label>'+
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
function aiPrompt(topic,level,size){
 return 'Temat kursu: '+topic+'\nPoziom: '+level+'\nRozmiar: '+size+' '+(size==1?'rozdział':'rozdziały')+', w każdym 4 lekcje po 6 zadań.\nNazwa kursu: krótka, po polsku, opisująca temat.'
}
function aiClean(t){
 t=String(t||'').replace(/^\uFEFF/,'').replace(/```[a-z]*\n?/gi,'');
 var i=t.toLowerCase().indexOf('kurs;rozdzial;lekcja');return (i>=0?t.slice(i):t).replace(/\s+$/,'')+'\n'
}
var aiBusy=null;
function aiMake(){
 var c=aiKeep(),msg=document.getElementById('aiMsg'),topic=aiField('aiTopic').replace(/\s+/g,' ').trim(),key=c.keys[c.p],model=c.custom[c.p]||c.model[c.p]||aiDefaults(c.p)[0];
 if(aiBusy){msg.textContent='Kurs już powstaje…';return}
 if(!key){msg.textContent='Wpisz klucz API.';return}
 if(topic.length<3){msg.textContent='Wpisz temat kursu.';return}
 var user=aiPrompt(topic,aiField('aiLevel'),+aiField('aiSize')||1);
 msg.textContent='Tworzę kurs. To może potrwać 1–3 minuty…';
 function done(text){aiBusy=null;
  var csv=aiClean(text);
  try{var items=parseCSV(csv)}catch(e){var el=document.getElementById('paste');if(el)el.value=csv;
   var m=document.getElementById('aiMsg');if(m)m.textContent='AI zwróciło niepoprawny plik: '+(e.message||'')+' Popraw go w polu powyżej albo spróbuj ponownie.';return}
  addCourses(items)}
 function fail(t){aiBusy=null;var m=document.getElementById('aiMsg');if(m)m.textContent=t}
 if(c.p==='claude'){
  var h=aiClaudeHeaders(key);h['anthropic-beta']='server-side-fallback-2026-07-01';
  aiBusy=aiXHR('POST','https://api.anthropic.com/v1/messages',h,{model:model,max_tokens:16000,system:AI_SYSTEM,fallbacks:'default',messages:[{role:'user',content:user}]},function(s,j){
   if(s!==200||!j)return fail(aiError(s,j));
   if(j.stop_reason==='refusal')return fail('Model odmówił utworzenia kursu na ten temat. Zmień temat.');
   done((j.content||[]).filter(function(b){return b.type==='text'}).map(function(b){return b.text}).join(''))})
 }else{
  aiBusy=aiXHR('POST','https://openrouter.ai/api/v1/chat/completions',{'Authorization':'Bearer '+key,'Content-Type':'application/json','X-Title':'Skok'},{model:model,max_tokens:16000,messages:[{role:'system',content:AI_SYSTEM},{role:'user',content:user}]},function(s,j){
   if(s!==200||!j)return fail(aiError(s,j));
   if(j.error)return fail(aiError(j.error.code||s,j));
   var ch=j.choices&&j.choices[0],t=ch&&ch.message&&ch.message.content;
   if(typeof t!=='string'||!t)return fail('Model nie zwrócił treści. Spróbuj innego modelu.');
   done(t)})
 }
}
function toggleAI(){S.ai=!S.ai;save();settings()}
