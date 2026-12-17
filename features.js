
var audioFiles=AUDIO_HERE;
var dictation=document.createElement('audio');
var placement=false;
var secretTaps=0,secretTime=0;
S.alpha=!!S.alpha;
S.secret=!!S.secret;
S.passed=S.passed||{};
if(!visible(S.c))S.c=1;

function visible(c){
 return c===0?S.secret:c===2?S.alpha:true;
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
 show(btn('‹ Profil','home(2)','bare')+'<h2>Ustawienia</h2><div class="card"><h3>Funkcje eksperymentalne</h3><div class="row"><b>Muzyka · alfa</b><button role="switch" aria-checked="'+S.alpha+'" onclick="toggleMusic()">'+(S.alpha?'Włączona':'Wyłączona')+'</button></div></div>'+
 (S.secret?btn('Ukryj kurs jailbreaku','hideSecret()','choice'):'')+nav(-1));
}
function toggleMusic(){
 S.alpha=!S.alpha;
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
 show(btn('‹ Angielski','course(1)','bare')+'<h2>Test na przeskoczenie</h2><div class="card"><h3>'+D[1][i][0]+'</h3><p>Zdobądź co najmniej 8 z 10 punktów, aby zaliczyć rozdział i otworzyć następny. Każde zadanie ma jedną próbę. Przygotuj dźwięk do dwóch zadań ze słuchu.</p></div>'+
 btn('Zacznij test','beginJump('+i+')','primary')+btn('Wróć na ścieżkę','course(1)','choice'));
}
function beginJump(i){
 S.c=1;
 placement=true;I=i;J=4;P=0;fails=0;miss={};
 var lessons=D[1][i][1].slice(0,4);
 var groups=lessons.map(function(l){return mix(l[2].slice(0,5))});
 Q=[];
 for(var k=0;k<8;k++)Q.push(groups[k%4].pop().concat([k%4===0?'luka':k%4===1?'kolejnosc':k%4===2?'wpisz':'wybor']));
 var oral=groups.map(function(g){return g.pop()});
 Q.splice(3,0,oral[0].concat(['sluch']));
 Q.splice(8,0,oral[2].concat(['rozumienie']));
 L=['Test na przeskoczenie','',Q];
 ask();
}
function finishJump(){
 locked=true;
 var score=10-fails,passed=score>=8;
 placement=false;
 if(passed){
  if(!S.passed[I]){S.x+=20;S.days[day(0)]=(S.days[day(0)]||0)+20}
  S.passed[I]=true;
  if(D[1][I+1])S.resume=I+1;
  save();
 }
 show('<div class="card '+(passed?'good':'bad')+'"><h2>'+score+' / 10</h2><p>'+
 (passed?'Rozdział zaliczony. Pominięte lekcje pozostają dostępne do ćwiczeń.':'Do zaliczenia potrzeba 8 punktów. Przejrzyj lekcje lub spróbuj ponownie.')+'</p></div>'+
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
function listeningTask(){
 return '<h2>Zapisz to, co słyszysz</h2><div class="row voice">'+btn('▶ Odtwórz','playEnglish(false)','hint')+btn('Wolniej','playEnglish(true)')+'</div><p id="voiceStatus" role="status"></p>'+
 '<form onsubmit="typed();return false"><input id="entry" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Odpowiedź po angielsku" placeholder="Wpisz po angielsku"><button class="primary">Sprawdź</button></form>';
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
