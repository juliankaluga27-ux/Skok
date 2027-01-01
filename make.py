import json
def sections(name,en=False):
 out=[]
 for row in open(name):
  row=row.strip()
  if row.startswith('#'): out.append([row[1:],[]]);continue
  t,*a=row.split('|')
  if en: lesson=[t,'Przeczytaj pary. Potem wybierz tłumaczenie i ułóż zdanie z rozsypanki.',[x.split('=') for x in a]]
  else:
   lesson=[t,a[0],[[x.split('=')[0]]+x.split('=')[1].split('/') for x in a[1:]]]
   assert all(len(q)==4 for q in lesson[2])
  out[-1][1].append(lesson)
 return out
music=[['Poznaj klawisze',[['Pierwsze trzy','C, D i E to trzy kolejne białe klawisze. C znajdziesz po lewej stronie grupy dwóch czarnych.','012'],['Litery i sylaby','Do = C, re = D, mi = E, fa = F, sol = G.','02314'],['Cała oktawa','La = A, si = H. W polskim nazewnictwie H odpowiada angielskiemu B. Wyższe C zamyka oktawę.','567405'],['Bez podpisów','Odszukaj klawisz z pamięci. Skrajne białe klawisze to C oraz wyższe C.','63051427'],['Szybka runda','Wszystkie białe klawisze w rozsypce. Graj spokojnie i dokładnie, liczy się trafienie.','4715206374']]],
['Czytanie nut',[[t,'W kluczu wiolinowym C leży na krótkiej linii pod pięciolinią. D jest tuż nad nią, a E na pierwszej linii od dołu. Każde następne pole lub linia to kolejny biały klawisz.',s] for t,s in [('C, D, E','20102'),('F i G','43234'),('A, H i C','65746'),('Nutowy sprawdzian','26140735'),('Cała pięciolinia','0246135727531')]]],
['Trenuj słuch',[[t,'Dotknij „Posłuchaj” i znajdź ten sam dźwięk. Możesz powtarzać odsłuch. Zacznij przy małej głośności.',s] for t,s in [('Dwa dźwięki','04044'),('Trzy dźwięki','20402'),('Pięć dźwięków','31042'),('Pełna oktawa','54607213'),('Duże skoki','07362514')]]],
['Zagraj utwór',[[t,'L. van Beethoven, IX Symfonia, op. 125, finał. Temat „Ody do radości” z wydania Schott (1826), uproszczony i przeniesiony do C-dur. Graj we własnym tempie.',s] for t,s in [('Pierwsza fraza','22344321'),('Dokończ temat','0012211'),('Inne zakończenie','0012100'),('Cały fragment','223443210012211223443210012100')]]]]
import mat
data=[sections('kurs.txt'),sections('en.txt',True),music,mat.course()]
tips=open('tips.txt').read().splitlines()
for i,unit in enumerate(data[1]):
 for j,l in enumerate(unit[1]):l[1]=tips[i*4+j]
for c in [0,1]:
 for i,(name,ls) in enumerate(data[c]):
  qs=[l[2][k] for k in (0,2) for l in ls]
  if c==1:qs=[l[2][(i+j+k)%5] for k in (0,2) for j,l in enumerate(ls)]
  ls.append(['Sprawdzian · '+name,'Przypomnij sobie cztery lekcje. Spróbuj rozwiązać osiem zadań bez podpowiedzi. Na końcu zobaczysz wynik pierwszych prób.',qs])
RYTM='Paski nut przesuwają się do zielonej linii. Dotknij klawisza, gdy pasek jej dotknie. Na końcu zobaczysz procent poprawności.'
songs=[
 ('Panie Janie','Tradycyjny kanon Frère Jacques, J. B. Weckerlin, Chansons et rondes enfantines, XIX w. Jednogłosowa wersja w C-dur. W zakończeniu używamy wyższego G.', [('01200120','11111111'),('234234','112112'),('454320454320','hhhh11hhhh11'),('040040','112112')]),
 None]
songs[1]=('Mrugaj, gwiazdko','Francuska melodia Ah, vous dirai-je, maman, temat wariacji Mozarta KV 265, wydanie Breitkopf i Härtel, 1878. Uproszczona linia melodii w C-dur.',[('0044554','1111112'),('3322110','1111112'),('44332214433221','11111121111112'),('00445543322110','11111121111112')])
songs+=[
 ('Wlazł kotek','Polska piosenka ludowa „Wlazł kotek na płotek”. Uproszczona linia melodii w C-dur.',[('422311','111111'),('024','112'),('422311','111111'),('020','112')]),
 ('Mary i owieczka','Mary Had a Little Lamb, melodia Lowella Masona do wiersza Sarah Josepha Hale (1830). Uproszczona linia melodii w C-dur.',[('2101222','1111112'),('111244','112112'),('21012222','11111111'),('11210','11114')]),
 ('Dzwoneczki','Refren Jingle Bells, James Lord Pierpont, One Horse Open Sleigh, Oliver Ditson, 1857. Uproszczona linia melodii w C-dur.',[('222222','112112'),('24012','11dq4'),('333332222','dq11111qq'),('11214','11122')]),
 ('Gorące bułeczki','Angielska rymowanka uliczna Hot Cross Buns, znana od XVIII w. Linia melodii w C-dur.',[('210','112'),('210','112'),('00001111','hhhhhhhh'),('210','112')]),
 ('Most londyński','Angielska piosenka ludowa London Bridge Is Falling Down, wydana m.in. w Gammer Gurton’s Garland (1784). Uproszczona linia melodii w C-dur.',[('4543234','dq11112'),('123234','112112'),('4543234','dq11112'),('1420','2213')]),
 ('Płyń, łódeczko','Amerykański kanon Row, Row, Row Your Boat z XIX w. Melodia w C-dur, w metrum 6/8 zapisana ćwierćnutami i ósemkami.',[('00012','dd1hd'),('23234','1h1h3'),('777444222000','hhhhhhhhhhhh'),('43210','1h1h3')]),
 ('Gdy święci maszerują','Amerykański spiritual When the Saints Go Marching In, tradycyjny. Uproszczona linia melodii w C-dur.',[('02340234','11141114'),('02342021','11122224'),('221002443','111312114'),('2342010','1122224')]),
 ('Przy księżycu','Francuska piosenka Au clair de la lune, XVIII w. Dwa pierwsze wersy w C-dur, bez części środkowej.',[('000121','111122'),('02110','11114'),('000121','111122'),('02110','11114')])]
# 3.6: nowe piosenki na końcu, żeby postęp w starszych lekcjach się nie przesunął
songs+=[
 ('Kołysanka','Johannes Brahms, Wiegenlied op. 49 nr 4, N. Simrock, 1868. Uproszczona linia melodii w C-dur.',[('224224','112112'),('2476554','1121112'),('1231123','1121112'),('1365467','1121113')]),
 ('Poranek','Edvard Grieg, Peer Gynt, suita nr 1 op. 46, Poranek (1888). Początkowy temat fletu przeniesiony do C-dur.',[('421012','hhhhh2'),('421012','hhhhh2'),('124245','hhhhh2'),('254210','hhhhh2')]),
 ('Oh! Susanna','Stephen Foster, Oh! Susanna, 1848. Zwrotka w uproszczeniu, w C-dur.',[('0124454201','hh11dh11dh'),('22101','11114'),('0124454201','hh11dh11dh'),('22110','11114')])]
# 3.7: kolejne piosenki, znów na końcu listy
songs+=[
 ('Stary MacDonald','Amerykańska piosenka ludowa Old MacDonald Had a Farm, znana od początku XX w. Uproszczona linia melodii w C-dur.',[('0004554','1111112'),('22110','11114'),('0004554','1111112'),('22110','11114')]),
 ('Ten staruszek','Angielska wyliczanka This Old Man, wydana m.in. w English Folk-Songs for Schools (1906). Uproszczona linia melodii w C-dur.',[('424424','112112'),('5432123','1111112'),('234000001234','hh11hhhhhhh2'),('4113210','1111114')]),
 ('Kumbaja','Spiritual Kum ba yah, spisany w latach 20. XX w. Uproszczona linia melodii w C-dur.',[('02444554','hh111112'),('02444321','hh111112'),('02444554','hh111112'),('320110','111114')])]
for title,src,parts in songs:
 songs_ls=[]
 for j,(s,dur) in enumerate(parts):
  songs_ls.append([['Początek','Druga fraza','Środek','Zakończenie'][j],src,s,dur])
 s=''.join(a for a,b in parts);dur=''.join(b for a,b in parts)
 songs_ls.extend([['Cała piosenka',src,s,dur],['W rytmie',src+' '+RYTM,s,dur,'rytm']])
 music.append([title,songs_ls])
for l,d in zip(music[3][1],['11111111','1111dq2','1111dq2','111111111111dq2111111111111dq2']):l.append(d)
music[3][1].append(['W rytmie',music[3][1][3][1]+' '+RYTM,music[3][1][3][2],music[3][1][3][3],'rytm'])
for u in music[3:]:
 for l in u[1]:assert len(l[2])==len(l[3]) and set(l[3])<=set('1234hdq')
for unit,row in zip(data[0],open('labs.txt')):
 title,intro,q,a,q2,a2,q3,a3=row.strip().split('|')
 unit[1].append(['Praktyka · '+title,intro,[[q,a,'','','kolejnosc'],[q2,a2,'','','wpisz'],[q3,a3,'','','wpisz']]])
import csv
header=['kurs','rozdzial','lekcja','teoria','typ','polecenie','odpowiedz','opcja2','opcja3']
with open('Skok-kursy.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';');w.writerow(header)
 for c in [1]:
  for title,ls in data[c]:
   for j,l in enumerate(ls):
    for k,q in enumerate(l[2]):
     if c==1:
      typ=['wybor','kolejnosc','wpisz','kolejnosc','wybor'][k%5]
      if typ=='wybor':a=[q[0],q[1]]+[p[1] for p in l[2] if p[1]!=q[1]][:2]
      else:a=[q[1],q[0],'','']
     elif len(q)==5:typ=q[4];a=q[:4]
     else:typ='wybor';a=q
     theory=l[1]
     if c==1 and j!=4:theory+='\n'+'\n'.join(x+' — '+y for x,y in l[2])
     w.writerow([['Jailbreak','Angielski'][c],title,l[0],theory if k==0 else '',typ]+a)
from pathlib import Path
from base64 import b64encode
import hashlib
sentences=list(dict.fromkeys(q[0] for _,lessons in data[1] for l in lessons[:4] for q in l[2]))
# Nagrania lektorów Kokoro są w repozytorium; nowe zdania nagrywa voice.py
files={s:'audio/en-%s.mp3'%hashlib.sha1(s.encode()).hexdigest()[:12] for s in sentences}
missing=[s for s,f in files.items() if not Path(f).exists()]
if missing:raise SystemExit('Brak nagrań dla %d zdań, np. %r. Uruchom: python voice.py KATALOG_MODELU'%(len(missing),missing[0]))
template=Path('ui.html').read_text().replace('Skok 3.0','Skok '+open('VERSION').read().strip()).replace('DATA_HERE',json.dumps(data,ensure_ascii=False).replace('∕','/')).replace('EXTRA_HERE',Path('extra.js').read_text()+Path('features.js').read_text()+Path('ai.js').read_text()+Path('powtorki.js').read_text()+Path('straznik.js').read_text().replace('VERSION_HERE',open('VERSION').read().strip())).replace('PIANO_HERE',json.dumps([b64encode(Path('audio/piano-%d.mp3'%i).read_bytes()).decode() for i in range(8)]))
Path('index.html').write_text(template.replace('AUDIO_HERE',json.dumps(files,ensure_ascii=False)))
inline={sentence:'data:audio/mpeg;base64,'+b64encode(Path(file).read_bytes()).decode() for sentence,file in files.items()}
Path('Skok-'+open('VERSION').read().strip()+'.html').write_text(template.replace('AUDIO_HERE',json.dumps(inline,ensure_ascii=False)))
