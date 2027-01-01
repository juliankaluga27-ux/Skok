
var audioFiles=AUDIO_HERE;
var dictation=document.createElement('audio');
var placement=false;
var secretTaps=0,secretTime=0;
S.secret=!!S.secret;
S.passed=S.passed||{};
if(!visible(S.c))S.c=1;

function visible(c){
 return c===0?S.secret:c===3?S.math!==false:true;
}
function tapLogo(){
 var now=Date.now();
 if(now-secretTime>1800)secretTaps=0;
 secretTime=now;
 if(++secretTaps===7){
  secretTaps=0;
  S.secret=true;
  course(0);
 }
}
function settings(){
 show(btn('‹ Profil','home(2)','bare')+'<h2>Ustawienia</h2><div class="card"><h3>Lekcje</h3><div class="row"><b>Zadania ze słuchu</b><button role="switch" aria-checked="'+(S.listen!==false)+'" onclick="toggleListen()">'+(S.listen!==false?'Włączone':'Wyłączone')+'</button></div><p class="muted">Wyłączone zastępują dyktanda i rozumienie ze słuchu zadaniami pisemnymi, np. gdy nie masz słuchawek.</p></div><div class="card"><h3>Funkcje eksperymentalne</h3><div class="row"><b>Matematyka · beta</b><button role="switch" aria-checked="'+visible(3)+'" onclick="toggleMath()">'+(visible(3)?'Włączona':'Wyłączona')+'</button></div><p class="muted">100 lekcji w 20 rozdziałach: od liczb do 1000 po równania i procenty.</p><div class="row"><b>Kursy z AI · eksperyment</b><button role="switch" aria-checked="'+!!S.ai+'" onclick="toggleAI()">'+(S.ai?'Włączone':'Wyłączone')+'</button></div><p class="muted">Tworzy własny kurs z dowolnego tematu przez OpenRouter (wszystkie modele) albo Claude API. Potrzebny jest własny klucz API, który zostaje tylko na tym urządzeniu. Kurs pojawi się w Moich kursach CSV.</p></div>'+backupCard()+
 (S.secret?btn('Ukryj kurs jailbreaku','hideSecret()','choice'):'')+nav(-1));
}
function toggleMath(){
 S.math=!visible(3);
 if(!visible(S.c))S.c=1;
 save();
 settings();
}
function hideSecret(){
 S.secret=false;
 if(S.c===0)S.c=1;
 save();
 settings();
}
function unlocked(chapter){
 if(chapter===0||S.passed[chapter]||S.passed[chapter-1])return true;
 if(D[1][chapter][1].some(function(_,j){return S.d['1-'+chapter+'-'+j]}))return true;
 return !!S.d['1-'+(chapter-1)+'-4'];
}
function chapterReady(i){
 return D[1][i][1].slice(0,4).every(function(_,j){return S.d['1-'+i+'-'+j]});
}
function isSkipped(i,j){
 return S.c===1&&S.passed[i]&&!S.d[id(i,j)];
}
function goLesson(i,j){
 if(S.c!==1||S.d[id(i,j)]||isSkipped(i,j)||(unlocked(i)&&(j!==4||chapterReady(i))))start(i,j);
 else jumpIntro(i);
}
function jumpIntro(i){
 placement=false;
 show(btn('‹ Angielski','course(1)','bare')+'<h2>Test na przeskoczenie</h2><div class="card"><h3>'+D[1][i][0]+'</h3><p>Zdobądź co najmniej 8 z 10 punktów, aby zaliczyć rozdział i otworzyć następny. Każde zadanie ma jedną próbę.'+(listening()?' Przygotuj dźwięk do dwóch zadań ze słuchu.':'')+'</p></div>'+
 btn('Zacznij test','beginJump('+i+')','primary')+btn('Wróć na ścieżkę','course(1)','choice'));
}
function beginJump(i){
 S.c=1;
 placement=true;reviewing=false;jumpErrors=[];straznikRun++;skipListen=false;I=i;J=4;P=0;fails=0;miss={};
 var lessons=D[1][i][1].slice(0,4);
 var groups=lessons.map(function(l){return mix(l[2].slice(0,5))});
 Q=[];
 for(var k=0;k<8;k++)Q.push(groups[k%4].pop().concat([k%4===0?'luka':k%4===1?'kolejnosc':k%4===2?'wpisz':'wybor']));
 var oral=groups.map(function(g){return g.pop()});
 Q.splice(3,0,oral[0].concat([listenMode('sluch')]));
 Q.splice(8,0,oral[2].concat([listenMode('rozumienie')]));
 L=['Test na przeskoczenie','',Q];
 ask();
}
function finishJump(){
 locked=true;
 var score=10-fails,passed=score>=8;
 placement=false;
 if(passed){
  if(!S.passed[I]){S.x+=20;S.days[day(0)]=(S.days[day(0)]||0)+20}
  // zaliczenie rozdziału zalicza też wszystkie wcześniejsze
  for(var k=0;k<=I;k++)S.passed[k]=true;
  if(D[1][I+1])S.resume=I+1;
  jumpErrors.forEach(addReview);
  save();
 }
 var ev=passed?straznikReport('skok',score,10,true,20):null;
 show('<div class="card '+(passed?'good':'bad')+'"><h2>'+score+' / 10</h2><p>'+
 (passed?'Rozdział zaliczony'+(I?' razem z wcześniejszymi':'')+'. Pominięte lekcje pozostają dostępne do ćwiczeń.':'Do zaliczenia potrzeba 8 punktów. Przejrzyj lekcje lub spróbuj ponownie.')+'</p></div>'+straznikSlot(ev)+
 (passed&&D[1][I+1]?btn('Przejdź do następnego rozdziału','start('+(I+1)+',0)','primary'):'')+
 (!passed?btn('Spróbuj ponownie','jumpIntro('+I+')','primary'):'')+btn('Wróć do angielskiego','course(1)','choice'));
}
function playEnglish(slow){
 var source=audioFiles[Q[P][0]],status=document.getElementById('voiceStatus');
 if(!source)return;
 dictation.pause();
 dictation.src=source;
 dictation.playbackRate=slow ? 0.78 : 1;
 var started=dictation.play();
 if(started&&started.catch)started.catch(function(){if(status)status.textContent='Sprawdź dźwięk i dotknij Odtwórz ponownie.'});
}
// Zadania ze słuchu można wyłączyć na stałe (Ustawienia) albo na resztę lekcji przyciskiem „Nie mogę teraz słuchać”.
var skipListen=false;
function listening(){return S.listen!==false&&!skipListen}
function listenMode(m){return listening()||(m!=='sluch'&&m!=='rozumienie')?m:m==='sluch'?'wpisz':'slowo'}
function cantListenButton(){return btn('🔇 Nie mogę teraz słuchać','cantListen()','bare')}
function cantListen(){
 skipListen=true;dictation.pause();
 for(var k=P;k<Q.length;k++)if(Q[k][2]==='sluch'||Q[k][2]==='rozumienie')Q[k]=Q[k].slice(0,2).concat([listenMode(Q[k][2])]);
 ask();
}
function toggleListen(){S.listen=S.listen===false;skipListen=false;save();settings()}
function listeningTask(){
 return '<h2>Zapisz to, co słyszysz</h2><div class="row voice">'+btn('▶ Odtwórz','playEnglish(false)','hint')+btn('Wolniej','playEnglish(true)')+'</div><p id="voiceStatus" role="status"></p>'+
 '<form onsubmit="typed();return false"><input id="entry" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Odpowiedź po angielsku" placeholder="Wpisz po angielsku"><button class="primary">Sprawdź</button></form>'+cantListenButton();
}
function melodyStrip(){
 var cells='';
 for(var k=0;k<Q.length;k++){
  var n=+Q[k],y=74-7*n;
  cells+='<div class="beat"><svg width="48" height="92" viewBox="0 0 48 92"><path d="M0 18H48M0 32H48M0 46H48M0 60H48M0 74H48" stroke="#cbc5e8"/>'+
  (n===0?'<path d="M14 88H34" stroke="#7d719c"/>':'')+
  '<ellipse cx="22" cy="'+(y+14)+'" rx="7" ry="5" fill="#5342af"/><path d="M28 '+(y+14)+'v-25" stroke="#5342af" stroke-width="2"/></svg><span>'+notes[n]+'</span></div>';
 }
 return '<div class="melody" aria-label="Pasek melodii"><div class="playhead"></div><div class="track" id="track">'+cells+'</div></div>';
}
function moveStrip(index,animate){
 var track=document.getElementById('track');
 if(!track)return;
 track.style.transition=animate?'transform 160ms ease':'none';
 track.style.webkitTransition=animate?'-webkit-transform 160ms ease':'none';
 track.style.transform=track.style.webkitTransform='translateX('+(-48*index)+'px)';
}
function backupCard(){
 return '<div class="card"><h3>Kopia postępu</h3><p>'+(nativeSave()?'Postęp zapisuje się w pliku skok-postep.json w folderze Dokumenty aplikacji Skok. Plik zostaje po aktualizacji. Widać go w aplikacji Pliki lub w iTunes.':'Postęp zapisuje się w tej przeglądarce. Zrób kopię, aby przenieść go na inne urządzenie lub do aplikacji.')+'</p>'+
 btn('Zapisz kopię do pliku','exportBackup()','choice')+btn('Wczytaj kopię','importMenu()','choice')+'</div>';
}
function exportBackup(){
 var text=backup(),a=document.createElement('a');
 if(!nativeSave()&&window.Blob&&window.URL&&URL.createObjectURL&&'download' in a){
  a.href=URL.createObjectURL(new Blob([text],{type:'application/json'}));a.download='skok-postep.json';
  document.body.appendChild(a);a.click();document.body.removeChild(a);
 }
 show(btn('‹ Ustawienia','settings()','bare')+'<h2>Kopia postępu</h2><p>'+(nativeSave()?'Plik skok-postep.json jest już aktualny. ':'')+'Możesz też skopiować cały tekst poniżej i zachować go np. w notatkach.</p><textarea id="paste" readonly rows="8" onclick="this.select()">'+escapeText(text)+'</textarea>'+nav(-1));
}
function importMenu(){
 show(btn('‹ Ustawienia','settings()','bare')+'<h2>Wczytaj kopię</h2><p>Wybierz plik skok-postep.json albo wklej tekst kopii. Obecny postęp zostanie zastąpiony.</p><input type="file" id="upload" accept=".json,application/json,text/plain" onchange="readBackup(this)"><textarea id="paste" rows="8" placeholder="Wklej kopię"></textarea><p id="msg" role="status"></p>'+btn('Wczytaj','restore(document.getElementById(\'paste\').value)','primary')+nav(-1));
}
function readBackup(input){
 var file=input.files&&input.files[0];if(!file||!window.FileReader)return;
 var reader=new FileReader();reader.onload=function(){document.getElementById('paste').value=reader.result};reader.readAsText(file);
}
function restore(text){
 var msg=document.getElementById('msg');
 try{
  var data=JSON.parse(text);
  if(!data||data.app!=='Skok'||!data.state||typeof data.state.d!=='object')throw Error('To nie jest kopia Skoka.');
  S=data.state;
  try{localStorage.skokCSV=JSON.stringify(data.csv||[])}catch(e){}
  save();location.reload();
 }catch(e){if(msg)msg.textContent=e.message||'Nie udało się wczytać kopii.'}
}
// Moduł to 100 kolejnych lekcji; rozdział należy do modułu, w którym się zaczyna.
var MODULE=100,LEVELS=[0,5,10,20],moduleNames=[['Jailbreak od podstaw'],['Pre A1 · Pierwsze kroki','A1 · Start','A2 · Codzienność','B1 · Swobodne rozmowy'],['Pianino od podstaw','Więcej piosenek'],['Matematyka · beta']];
// Angielski dzieli się na poziomy CEFR (rozdziały od LEVELS), pozostałe kursy na moduły po 100 lekcji
function moduleOf(c,i){if(c===1){var m=0;for(var k=1;k<LEVELS.length;k++)if(i>=LEVELS[k])m=k;return m}var n=0;for(var k=0;k<i;k++)n+=D[c][k][1].length;return Math.floor(n/MODULE)}
function moduleCard(c,m){
 var done=0,total=0;
 D[c].forEach(function(u,i){if(moduleOf(c,i)!==m)return;u[1].forEach(function(l,j){total++;if(S.d[c+'-'+i+'-'+j]||(c===1&&S.passed[i]))done++})});
 return '<div class="module"><small>'+(c===1?'Poziom '+(m+1)+' z '+LEVELS.length:'Moduł '+(m+1))+'</small><h3>'+((moduleNames[c]||[])[m]||'Moduł '+(m+1))+'</h3><p>'+done+' z '+total+' lekcji</p>'+bar(done,total)+'</div>';
}
