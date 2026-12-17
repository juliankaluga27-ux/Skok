var library=[],miss={},answerText='',mode='',guideAt=0,guideSet=[],tempo=80,timer=0,preview=false;
function escapeText(t){return t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;')}
function parseCSV(raw){
 if(raw.length>900000)throw Error('Limit to 900 000 znaków.');
 raw=raw.replace(/^\uFEFF/,'').replace(/\r\n?/g,'\n');
 var delim=raw.split('\n')[0].indexOf(';')>=0?';':',',rows=[],r=[],f='',quote=false;
 for(var i=0;i<=raw.length;i++){
  var c=raw.charAt(i)||'\n';
  if(c=='"'){if(quote&&raw.charAt(i+1)=='"'){f+='"';i++}else quote=!quote}
  else if(!quote&&(c==delim||c=='\n')){r.push(f.trim());f='';if(c=='\n'){if(r.join(''))rows.push(r);r=[]}}
  else f+=c
 }
 if(quote)throw Error('Brakuje zamykającego cudzysłowu.');
 if(!rows.length||rows.shift().join(';').toLowerCase()!='kurs;rozdzial;lekcja;teoria;typ;polecenie;odpowiedz;opcja2;opcja3')throw Error('Skopiuj nagłówek z przykładowego CSV.');
 if(!rows.length||rows.length>1500)throw Error('Plik powinien zawierać od 1 do 1500 zadań.');
 var incoming=[];
 function get(a,s,b){for(var n=0;n<a.length;n++)if(a[n][0]===s)return a[n];a.push(b);return b}
 rows.forEach(function(a,k){
 function fail(t){throw Error('Wpis '+(k+1)+' · '+t)}
 if(a.length!=9||!a[0]||!a[1]||!a[2]||!a[5]||!a[6])fail('Wymagane 9 kolumn, tytuły, polecenie i odpowiedź.');
 if(['wybor','wpisz','kolejnosc'].indexOf(a[4])<0)fail('Nieznany typ zadania.');
 if(a[4]=='wybor'&&(!a[7]||!a[8]||a[6]==a[7]||a[7]==a[8]||a[8]==a[6]))fail('Wybór wymaga trzech różnych odpowiedzi.');
 var u=get(incoming,a[0],[a[0],[]])[1],ls=get(u,a[1],[a[1],[]])[1],l=get(ls,a[2],[a[2],a[3],[]]);
 if(!l[1])fail('Dodaj teorię w pierwszym wierszu lekcji.');
 l[2].push([a[5],a[6].replace(/\s+/g,' '),a[7],a[8],a[4]])
 });return incoming
}
function refresh(){
 names.length=D.length=3;
 library.forEach(function(pair){names.push(escapeText(pair[0])+' · CSV');D.push(pair[1].map(function(u){return [escapeText(u[0]),u[1].map(function(l){return [escapeText(l[0]),escapeText(l[1]),l[2]]})]}))});
 if(!D[S.c])S.c=1
}
try{library=JSON.parse(localStorage.getItem('skokCSV'))||[]}catch(err){}
refresh();
function csvMenu(){
 stopPlay();
 var h=btn('‹ Nauka','home(0)','bare')+'<h2>Moje kursy CSV</h2>';
 library.forEach(function(a,i){h+=btn(escapeText(a[0])+'  →','course('+(3+i)+')','choice')});
 h+='<div class="card"><h3>Dodaj kurs</h3><p>Wybierz plik UTF-8 lub wklej tabelę z nagłówkiem. Użyj średników lub przecinków.</p><input type="file" id="upload" onchange="readFile(this)"><textarea id="paste" rows="5" placeholder="Wklej CSV tutaj"></textarea><div id="msg" role="status"></div>'+btn('Importuj kursy','importText()','primary')+'</div><p>Kolumny w kolejności</p><div class="card">kurs;rozdzial;lekcja;teoria;typ;polecenie;odpowiedz;opcja2;opcja3</div><p>Typy zadań to wybor, wpisz i kolejnosc. Przy wyborze podaj dwa błędne warianty. Teorię wystarczy podać przy pierwszym zadaniu lekcji. Kursy przechowywane są lokalnie.</p>';
 show(h)
}
function readFile(input){if(!input.files.length)return;var reader=new FileReader(),el=document.getElementById('paste'),msg=document.getElementById('msg');reader.onload=function(){el.value=reader.result;msg.textContent='Plik wczytany. Wybierz Importuj kursy.'};reader.onerror=function(){msg.textContent='Nie można odczytać pliku. Wklej tekst.'};reader.readAsText(input.files[0],'UTF-8')}
function importText(){
 var msg=document.getElementById('msg');
 try{var items=parseCSV(document.getElementById('paste').value),newLib=library.slice(),first=3+library.length;
 items.forEach(function(a){var original=a[0],n=1;while(newLib.some(function(b){return b[0]===a[0]}))a[0]=original+' ('+(++n)+')';newLib.push(a)});
 localStorage.setItem('skokCSV',JSON.stringify(newLib));library=newLib;save();refresh();course(first)
 }catch(e){msg.textContent=e.message||'Nie udało się zapisać kursu.'}
}
function normalize(s){return s.toLowerCase().replace(/[’‘]/g,"'").replace(/[.!?,]/g,'').trim().replace(/\s+/g,' ')}
function typed(){var el=document.getElementById('entry');if(el.value.trim())feedback(normalize(el.value)==normalize(answerText),escapeText(answerText))}
function textTask(a){
 var q=a[0];answerText=a[1];mode=a[4]||'wybor';
 if(S.c===1){
 mode=a[2]||['wybor','kolejnosc','luka','slowo','wpisz'][P%5];
 if(mode=='sluch'){answerText=a[0];return listeningTask()}
 if(mode=='slowo')return wordTask(a);
 if(mode=='rozumienie')return meaningTask(a);
 if(mode!='wybor'){q=a[1];answerText=a[0]}
 if(mode=='luka'){
 var w=a[0].split(' '),at=w.length>2?1:w.length-1;answerText=w[at].replace(/[!?,.]/g,'');w[at]='_____';q+=' · '+w.join(' ')
 }}
 if(mode=='kolejnosc'){
 words=mix(answerText.split(' '));chosen=[];return '<h2>Ułóż z podanych słów</h2><p>'+escapeText(q)+'</p><div id="words"></div>'}
 if(mode=='wpisz'||mode=='luka')return '<h2>'+(mode=='luka'?'Uzupełnij lukę':S.c==1?'Przetłumacz na angielski':'Wpisz odpowiedź')+'</h2><p>'+escapeText(q)+'</p><form onsubmit="typed();return false"><input id="entry" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="Twoja odpowiedź"><button class="primary">Sprawdź</button></form>';
 options=S.c==1?[a[1]].concat(Q.filter(function(b){return b[1]!=a[1]}).slice(0,2).map(function(b){return b[1]})):a.slice(1,4);
 return '<h2>'+escapeText(q)+'</h2>'+mix(options).map(function(x,b){return btn(escapeText(x),'answer('+b+',this)','choice')}).join('')
}
function coach(){guideAt=0;guideSet=mix([0,1,2,3,4]);match()}
function match(){
 if(guideAt==5){show('<div class="card"><h2>Pary dopasowane!</h2><p>Teraz sprawdź, co pamiętasz. Ułożysz zdania i wpiszesz odpowiedzi bez listy tłumaczeń.</p></div>'+btn('Rozpocznij test','begin()','primary'));return}
 show(btn('‹ Wróć do teorii','start(I,J)','bare')+'<p><label>Trening · '+(guideAt+1)+' z 5</label></p>'+bar(guideAt,5)+'<h2>Znajdź angielski odpowiednik</h2><div class="card">'+Q[guideAt][1]+'</div>'+guideSet.map(function(n){return n<guideAt?'':btn(Q[n][0],'pair('+n+',this)','choice')}).join('')+'<div id="tip"></div>')
}
function pair(n,e){if(n==guideAt){guideAt++;match()}else{e.className='choice bad';document.getElementById('tip').textContent='To znaczy „'+Q[n][1]+'”. Spróbuj jeszcze raz.'}}
var pianoData=PIANO_HERE;
function sound(){
 try{
  if(navigator.audioSession)try{navigator.audioSession.type='playback'}catch(e){}
  ctx=ctx||new (window.AudioContext||window.webkitAudioContext)();
  if(ctx.resume)ctx.resume();
  if(!audioReady){audioReady=true;var b=ctx.createBuffer(1,1,22050),s=ctx.createBufferSource();s.buffer=b;s.connect(ctx.destination);(s.start?s.start(0):s.noteOn(0))}
  loadPiano();
 }catch(e){}
}
function loadPiano(){
 if(pianoTried||!ctx||!window.atob)return;pianoTried=true;
 pianoData.forEach(function(d,n){
  try{var bin=atob(d),a=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)a[i]=bin.charCodeAt(i);
  var p=ctx.decodeAudioData(a.buffer,function(buf){pianoBuf[n]=buf},function(){});if(p&&p.catch)p.catch(function(){})}catch(e){}
 });
}
function stopPlay(){clearTimeout(timer);preview=false}
function play(){
 stopPlay();sound();var b=document.getElementById('listen');if(!ctx){b.textContent='Brak obsługi dźwięku';return}preview=true;var k=0;
 function step(){if(!preview)return;if(k>=Q.length){stopPlay();moveStrip(P,false);b.textContent='▷ Posłuchaj';return}
 moveStrip(k,true);var n=+Q[k];tone(n);b.textContent='■  '+notes[n]+' · '+(k+1)+' / '+Q.length;
 var beats=({'1':1,'2':2,'4':4,h:.5,d:1.5,q:.5})[L[3][k++]];timer=setTimeout(step,60000/tempo*beats)}
 step()
}
function player(){return '<div class="row"><button id="listen" onclick="if(preview){stopPlay();this.textContent=\'▷ Posłuchaj\'}else play()">▷ Posłuchaj</button><select aria-label="Tempo" onchange="tempo=+this.value">'+[55,80,110].map(function(v){return '<option '+(tempo==v?'selected':'')+' value="'+v+'">'+v+' BPM</option>'}).join('')+'</select></div>'}
function playlist(){
 stopPlay();var h=btn('‹ Muzyka','home(0)','bare')+'<h2>Zagraj piosenkę</h2><p>Posłuchaj melodii, a potem zagraj na klawiszach we własnym tempie. Liczy się kolejność dźwięków.</p>';
 var order=[];for(var s=4;s<D[2].length;s++)order.push(s);order.push(3);
 order.forEach(function(i){h+='<div class="card"><h3>'+(i==3?'Oda do radości · fragment':D[2][i][0])+'</h3>'+btn('Zagraj  →','start('+i+','+(i==3?3:4)+')','primary')+btn('Ucz się po fragmencie','start('+i+',0)','choice')+(i==3?'':btn('Zagraj z pamięci','start('+i+',5)','choice'))+'</div>'});show(h)
}
function nextLesson(){var i=I,j=J+1;if(!D[S.c][i][1][j]){i++;j=0}if(D[S.c][i])start(i,j);else home(0)}
function gap(sentence){
 var w=sentence.split(' '),at=-1;
 w.forEach(function(x,k){var c=x.replace(/[!?,.]/g,'');if(/^[A-Za-z]{3,}$/.test(c)&&(at<0||c.length>w[at].replace(/[!?,.]/g,'').length))at=k});
 if(at<0)at=w.length>2?1:w.length-1;
 var word=w[at].replace(/[!?,.]/g,'');w[at]=w[at].replace(word,'_____');
 return [w.join(' '),word];
}
function others(a,pick){
 var seen=[pick(a).toLowerCase()],out=[];
 Q.forEach(function(b){var v=pick(b);if(out.length<2&&seen.indexOf(v.toLowerCase())<0){seen.push(v.toLowerCase());out.push(v)}});
 return out;
}
function choices(){return options.map(function(x,b){return btn(escapeText(x),'answer('+b+',this)','choice')}).join('')}
function wordTask(a){
 var g=gap(a[0]);answerText=g[1];
 options=mix([g[1]].concat(others(a,function(b){return gap(b[0])[1]})));
 return '<h2>Wybierz brakujące słowo</h2><p>'+escapeText(a[1])+'</p><div class="card"><b>'+escapeText(g[0])+'</b></div>'+choices();
}
function meaningTask(a){
 answerText=a[1];
 options=mix([a[1]].concat(others(a,function(b){return b[1]})));
 return '<h2>Posłuchaj i wybierz znaczenie</h2><div class="row voice">'+btn('▶ Odtwórz','playEnglish(false)','hint')+btn('Wolniej','playEnglish(true)')+'</div><p id="voiceStatus" role="status"></p>'+choices();
}
var played=[];
function freePlay(){
 stopPlay();sound();played=[];
 var h=btn('‹ Muzyka','home(0)','bare')+'<h2>Wolna gra</h2><p>Graj, co chcesz. Ostatnie nuty pojawią się poniżej.</p><div class="card" id="played">·</div><div class="keys">';
 notes.forEach(function(x,b){h+=btn(x,'freeKey('+b+',this)')});
 [1,2,4,5,6].forEach(function(x){h+='<i class="black" style="left:'+(12.5*x-3.5)+'%"></i>'});
 show(h+'</div>'+btn('Wyczyść','freePlay()','choice'));
}
function freeKey(b){sound();tone(b);played.push(notes[b]);if(played.length>16)played.shift();document.getElementById('played').textContent=played.join(' ')}
