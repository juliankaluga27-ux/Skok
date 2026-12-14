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
music=[['Poznaj klawisze',[['Pierwsze trzy','C, D i E to trzy kolejne białe klawisze. C znajdziesz po lewej stronie grupy dwóch czarnych.','012'],['Litery i sylaby','Do = C, re = D, mi = E, fa = F, sol = G.','02314'],['Cała oktawa','La = A, si = H. W polskim nazewnictwie H odpowiada angielskiemu B. Wyższe C zamyka oktawę.','567405'],['Bez podpisów','Odszukaj klawisz z pamięci. Skrajne białe klawisze to C oraz wyższe C.','63051427']]],
['Czytanie nut',[[t,'W kluczu wiolinowym C leży na krótkiej linii pod pięciolinią. D jest tuż nad nią, a E na pierwszej linii od dołu. Każde następne pole lub linia to kolejny biały klawisz.',s] for t,s in [('C, D, E','20102'),('F i G','43234'),('A, H i C','65746'),('Nutowy sprawdzian','26140735')]]],
['Trenuj słuch',[[t,'Dotknij „Posłuchaj” i znajdź ten sam dźwięk. Możesz powtarzać odsłuch. Zacznij przy małej głośności.',s] for t,s in [('Dwa dźwięki','04044'),('Trzy dźwięki','20402'),('Pięć dźwięków','31042'),('Pełna oktawa','54607213')]]],
['Zagraj utwór',[[t,'L. van Beethoven, IX Symfonia, op. 125, finał. Temat „Ody do radości” z wydania Schott (1826), uproszczony i przeniesiony do C-dur. Graj we własnym tempie.',s] for t,s in [('Pierwsza fraza','22344321'),('Dokończ temat','0012211'),('Inne zakończenie','0012100'),('Cały fragment','223443210012211223443210012100')]]]]
data=[sections('kurs.txt'),sections('en.txt',True),music]
open('index.html','w').write(open('ui.html').read().replace('DATA_HERE',json.dumps(data,ensure_ascii=False).replace('∕','/')))
