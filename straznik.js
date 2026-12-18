// Strażnik: tweak kontroli rodzicielskiej daje dodatkowe minuty na iPadzie za naukę w Skoku.
// Skok tylko zgłasza zdarzenia (plik straznik-zdarzenia.json przez messageHandlers.straznik)
// i pokazuje nagrody z pliku straznik-nagrody.json. Liczby minut ustala admin Strażnika.
var VERSION='VERSION_HERE',straznikRun=0,straznikDone=-1,straznikWait=[];
function straznikNative(){try{return window.webkit.messageHandlers.straznik||null}catch(e){return null}}
function straznikRewards(){var n=window.STRAZNIK_NAGRODY;return n&&typeof n==='object'&&n.enabled===true?n:null}
function straznikEvents(){
 var list=[];
 try{list=JSON.parse(localStorage.getItem('skokStraznik'))||[]}catch(e){}
 return list instanceof Array?list:[];
}
function straznikCourse(c){return ['jailbreak','en','music','math'][c]||'csv'}
// Jedno ukończenie (jeden start lekcji lub testu) to najwyżej jedno zdarzenie.
// Wywoływać dopiero po save(), żeby postęp był zapisany przed zgłoszeniem.
function straznikReport(type,correct,total,passed,xp){
 var native=straznikNative();
 if(!native||straznikDone===straznikRun)return null;
 straznikDone=straznikRun;
 var at=Date.now(),chars='abcdefghijklmnopqrstuvwxyz0123456789',tail='';
 for(var k=0;k<4;k++)tail+=chars.charAt(Math.floor(Math.random()*chars.length));
 var unit=D[S.c]&&D[S.c][I],lesson=unit&&unit[1][J];
 var e={id:'skok-'+at+'-'+tail,type:type,at:at,course:straznikCourse(S.c),key:id(I,J),
  title:String((unit?unit[0]:'')+(type==='skok'?' · Test na przeskoczenie':lesson?' · '+lesson[0]:'')).replace(/<[^>]*>/g,'').replace(/&amp;/g,'&').slice(0,120),
  correct:correct,total:total,perfect:correct===total,passed:!!passed,xp:xp};
 var list=straznikEvents();
 list.push(e);
 if(list.length>100)list=list.slice(list.length-100);
 try{localStorage.setItem('skokStraznik',JSON.stringify(list))}catch(err){}
 try{native.postMessage(JSON.stringify({format:'straznik-events-1',app:'Skok',version:VERSION,events:list}))}catch(err){return null}
 return e.id;
}
function straznikSlot(eventId){
 if(!eventId||!straznikRewards())return '';
 straznikWait.push(eventId);
 setTimeout(function(){var el=document.getElementById('sz-'+eventId);if(el&&el.getAttribute('data-wait'))el.parentNode.removeChild(el)},8000);
 return '<p class="straznik" id="sz-'+eventId+'" data-wait="1" role="status">🛡 Strażnik sprawdza…</p>';
}
function straznikText(result){
 if(!result)return null;
 if(result.status==='ok'&&+result.minutes>0)return '🛡 Strażnik: +'+(+result.minutes)+' min';
 if(result.status==='limit')return 'Dzisiejsze nagrody już zebrane';
 if(result.status==='repeat')return 'Za powtórkę dziś bez nagrody';
 return '';
}
// Kod natywny wywołuje to po zmianie pliku straznik-nagrody.json.
window.straznikUpdate=function(json){
 if(!json||typeof json!=='object')return;
 window.STRAZNIK_NAGRODY=json;
 var results=json.results||{};
 straznikWait=straznikWait.filter(function(eventId){
  var el=document.getElementById('sz-'+eventId),text=straznikText(results[eventId]);
  if(text===null)return !!el;
  if(el){if(text&&json.enabled===true){el.textContent=text;el.removeAttribute('data-wait');el.className='straznik '+(results[eventId].status==='ok'?'good':'muted')}else el.parentNode.removeChild(el)}
  return false;
 });
};
function straznikToday(){var d=new Date();function two(n){return (n<10?'0':'')+n}return d.getFullYear()+'-'+two(d.getMonth()+1)+'-'+two(d.getDate())}
function straznikCard(){
 var n=straznikRewards();
 if(!n)return '';
 var rules=n.rules||{},today=n.today||{},earned=today.day===straznikToday()?+today.earned||0:0,max=+today.max||0,parts=[];
 [['lesson','Lekcja'],['exam','Egzamin'],['skok','Skok'],['perfect','Bez błędów']].forEach(function(r){if(+rules[r[0]]>0)parts.push(r[1]+' +'+(+rules[r[0]])+' min')});
 return '<div class="card"><h3>🛡 Nagrody Strażnika</h3>'+(n.child?'<p class="muted">'+escapeText(String(n.child))+'</p>':'')+
  '<p>Dziś: '+earned+(max?' z '+max:'')+' min</p>'+(max?bar(Math.min(earned,max),max):'')+(parts.length?'<p class="muted">'+parts.join(' · ')+'</p>':'')+'</div>';
}
