// Powtórki błędów: zadanie z błędem wraca po 1 dniu, po poprawnej odpowiedzi po 3, a potem po 7 dniach.
// Trzecia poprawna powtórka usuwa je z listy, a pomyłka zaczyna od nowa.
// S.rev[klucz]={c: kurs, a: [polecenie, odpowiedź], m: rodzaj zadania, s: etap, d: numer dnia powtórki}
// Wpis rozpoznaje zadanie po treści, nie po numerze rozdziału, więc przetrwa dodanie nowych lekcji.
var REVIEW_DAYS=[1,3,7],REVIEW_MAX=20,reviewing=false,reviewBack=1,reviewSet=[],reviewIndex=null,jumpErrors=[];
function today(){var n=new Date();return Math.round(Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())/864e5)}
function reviews(){return S.rev||(S.rev={})}
function reviewKey(c,a){return c+'|'+a[0]+'|'+a[1]}
// Muzyka: pojedyncze dźwięki z rozdziałów 1-3. Całe piosenki zostają na liście lekcji z błędami.
function reviewTask(){
 if(S.c!==2)return {c:S.c,a:[Q[P][0],Q[P][1]],m:S.c===1?mode:''};
 return I<3?{c:2,a:[I+'-'+J,''+Q[P]],m:''}:null;
}
function addReview(r){if(!r)return;r.s=0;r.d=today()+1;reviews()[reviewKey(r.c,r.a)]=r}
function reviewFail(){
 if(reviewing){var r=reviewSet[P];r.s=0;r.d=today()+1;reviews()[reviewKey(r.c,r.a)]=r}
 else addReview(reviewTask());
}
function reviewPass(){
 if(!reviewing||miss[P])return;
 var r=reviewSet[P];
 if(++r.s>=REVIEW_DAYS.length)delete reviews()[reviewKey(r.c,r.a)];
 else r.d=today()+REVIEW_DAYS[r.s];
 save();
}
function reviewFind(r){
 if(!D[r.c])return null;
 if(r.c===2){var p=r.a[0].split('-'),u=D[2][p[0]],m=u&&u[1][p[1]];return m?[+p[0],+p[1],r.a[1]]:null}
 if(!reviewIndex){
  reviewIndex={};
  D.forEach(function(course,c){if(c!==2)course.forEach(function(u,i){u[1].forEach(function(l,j){l[2].forEach(function(a){
   var k=reviewKey(c,a);if(!reviewIndex[k])reviewIndex[k]=[i,j,a];
  })})})});
 }
 return reviewIndex[reviewKey(r.c,r.a)]||null;
}
// Ukryte kursy i zadania, których nie ma już w kursie, są pomijane.
function reviewList(){
 var all=reviews(),out=[];
 for(var k in all)if(visible(all[k].c)&&reviewFind(all[k]))out.push(all[k]);
 return out.sort(function(a,b){return a.d-b.d});
}
// Termin dalszy niż 7 dni oznacza cofnięty zegar urządzenia.
function isDue(r){var t=today();return r.d<=t||r.d>t+7}
function dueReviews(){return reviewList().filter(isDue)}
function taskWord(n){var d=n%10,h=n%100;return n+' '+(n===1?'zadanie':d>1&&d<5&&(h<12||h>14)?'zadania':'zadań')}
function inDays(n){return n<=1?'jutro':'za '+n+' dni'}
function reviewBadge(){var n=dueReviews().length;return n?' <i class="badge">'+(n>99?'99+':n)+'</i>':''}
function reviewCard(){
 var all=reviewList(),due=all.filter(isDue),h='<div class="card"><h3>Powtórki błędów</h3>';
 if(due.length)h+='<p>Na dziś: <b>'+taskWord(due.length)+'</b>'+(due.length>REVIEW_MAX?' · po '+REVIEW_MAX+' naraz':'')+'</p>'+btn('Zacznij powtórkę  →','startReview()','primary');
 else if(all.length)h+='<p>Na dziś wszystko powtórzone. Następna powtórka '+inDays(all[0].d-today())+'.</p>';
 else h+='<p>Nie masz zadań do powtórki.</p>';
 return h+'<p class="muted">Zadanie z błędem wraca po 1, 3 i 7 dniach, ze wszystkich kursów razem. Pomyłka w powtórce zaczyna od nowa.'+(all.length?' Na liście: '+taskWord(all.length)+'.':'')+'</p></div>';
}
function startReview(){
 var due=dueReviews().slice(0,REVIEW_MAX);
 if(!due.length){home(1);return}
 stopPlay();placement=false;skipListen=false;
 reviewBack=S.c;reviewing=true;reviewSet=mix(due);P=0;fails=0;miss={};
 Q=reviewSet.map(function(r){var a=reviewFind(r)[2];return r.c===1?[a[0],a[1],listenMode(r.m)]:a});
 if(reviewSet.some(function(r){return r.c===2}))sound();
 ask();
}
// Każde zadanie powtórki może być z innego kursu, więc przed pokazaniem ustawiamy jego lekcję.
function reviewContext(){var r=reviewSet[P],f=reviewFind(r);S.c=r.c;I=f[0];J=f[1];L=D[S.c][I][1][J]}
function endReview(){if(reviewing){reviewing=false;S.c=reviewBack}}
// Błędne odpowiedzi do wyboru pochodzą z tej samej lekcji, a nie z innych zadań powtórki.
function taskPool(){return reviewing?L[2]:Q}
function finishReview(){
 endReview();locked=true;
 var n=Q.length,first=n-Object.keys(miss).length,left=dueReviews().length;
 S.x+=n;S.days[day(0)]=(S.days[day(0)]||0)+n;save();
 show('<div class="hero">'+art+'<small>Powtórka ukończona</small><h1>+'+n+' XP</h1><p>Za pierwszym razem<br>'+first+' z '+n+'</p></div><p>'+(first<n?'Zadania z pomyłką wrócą jutro.':'Wszystko poprawnie za pierwszym razem!')+'</p>'+
 (left?btn('Powtarzaj dalej · '+taskWord(left),'startReview()','primary'):'')+btn('Wróć do powtórek','home(1)',left?'choice':'primary'));
}
