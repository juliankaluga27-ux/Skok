# Skok 3.8 beta
Angielski ma 150 lekcji i sprawdzianów w 30 rozdziałach, podzielonych na poziomy Pre A1, A1, A2 i B1. Matematyka w becie ma 100 lekcji w 20 rozdziałach, a muzyka 116 lekcji z 16 piosenkami. Pozostałe kursy dzielą się na moduły po 100 lekcji. Skok współpracuje ze Strażnikiem, który daje dodatkowe minuty na iPadzie za naukę.

## Zapis postępu
Aplikacja na iOS zapisuje postęp, XP i zaimportowane kursy w pliku skok-postep.json w folderze Dokumenty. Plik zostaje po aktualizacji, także po zmianie wariantu paczki. Na iOS 11 i nowszych widać go w aplikacji Pliki w folderze Na moim iPhonie › Skok, a na iOS 9–10 w iTunes w zakładce Udostępnianie plików. Przy instalacji z Cydii lub Sileo plik trafia do /var/mobile/Documents. Odinstalowanie aplikacji z kontenerem usuwa plik, dlatego w Profil › Ustawienia › Kopia postępu możesz zapisać kopię i wczytać ją później, także na innym urządzeniu albo w przeglądarce.

## Dodawanie materiałów
Otwórz Moje kursy CSV. Wybierz plik lub wklej tekst wraz z pierwszym wierszem. Kliknij Importuj kursy. W systemie iOS 9 dostępność wyboru pliku zależy od urządzenia. Jeśli okno się nie pojawi, użyj pola tekstowego. Import tworzy osobny kurs i zachowuje wcześniejsze wersje. Skok-przyklad.csv dodaje dwie lekcje hiszpańskiego. Skok-kursy.csv to edytowalna wersja tekstowa kursu angielskiego. Import tych dwóch kursów jest opcjonalny. Nie zawiera odtwarzacza muzyki ani automatycznego treningu par.
Zapisuj jako UTF-8 z przecinkiem lub średnikiem. Zachowaj nagłówek i dziewięć kolumn. Kolejność wierszy ustala kolejność ćwiczeń. Pola z separatorem lub przejściem do nowej linii otocz podwójnymi cudzysłowami. Wewnętrzny cudzysłów zapisz dwukrotnie. Każda lekcja potrzebuje teorii w pierwszym wierszu.
- wybor wymaga poprawnej odpowiedzi i dwóch różnych błędnych opcji.
- wpisz porównuje odpowiedź ze wzorem po pominięciu wielkości liter i podstawowej interpunkcji. Synonimy mogą nie zostać uznane.
- kolejnosc dzieli poprawną odpowiedź na wyrazy rozdzielone spacjami.
Dla dwóch ostatnich typów zostaw obie opcje puste. Limit importu wynosi 1500 zadań i 900 000 znaków. Zachowaj pliki CSV jako kopię.

## Angielski
Nagrania czytają dwa neuronowe głosy US English z modelu Kokoro (licencja Apache 2.0): kobiecy af_heart i męski am_michael na zmianę. Nagrania są dołączone do aplikacji i działają offline. Zwykła lekcja ma osiem zadań:
- wybór tłumaczenia, układanie zdania, wpisanie brakującego słowa i tłumaczenie,
- Wybierz brakujące słowo: zdanie z luką i trzy słowa do wyboru,
- dwa dyktanda: wybierz Odtwórz lub Wolniej i wpisz usłyszane zdanie,
- Posłuchaj i wybierz znaczenie: zdanie słychać tylko z nagrania, a odpowiedź wybierasz z trzech polskich tłumaczeń.

Kurs ma cztery poziomy CEFR:
- Pre A1 · Pierwsze kroki (5 rozdziałów): pierwsze słowa, ja i ty, w klasie, jedzenie i picie, ciało i ubrania. Krótkie wyrażenia dla zupełnie początkujących i dzieci.
- A1 · Start (5 rozdziałów): od powitań po miasto i podróże.
- A2 · Codzienność (10 rozdziałów): od gramatyki w praktyce po przyrodę i pogodę.
- B1 · Swobodne rozmowy (10 rozdziałów): dom, szkoła, kultura, gramatyka B1 w dwóch częściach (strona bierna, mowa zależna, zdania względne, used to, present perfect continuous, drugi tryb warunkowy, must/might/can't, wish), uczucia, media, środowisko, podróże oraz praca i przyszłość.

Przy aktualizacji z wersji 3.6 lub starszej postęp przesuwa się o pięć nowych rozdziałów Pre A1, a jeśli był już jakiś postęp w angielskim, poziom Pre A1 jest od razu zaliczony.

Zadania ze słuchu można wyłączyć w Profil › Ustawienia › Zadania ze słuchu, np. gdy nie masz słuchawek. Dyktanda zamieniają się wtedy w tłumaczenie, a rozumienie ze słuchu w wybór słowa. Przycisk „Nie mogę teraz słuchać” robi to samo tylko w bieżącej lekcji. Przy wpisywaniu odpowiedzi jedna literówka jest uznawana. Aplikacja pokazuje wtedy poprawną pisownię. Dotyczy to odpowiedzi od czterech znaków.

Przy testach na przeskoczenie potrzeba 8 z 10 poprawnych odpowiedzi przy jednej próbie na zadanie. Zaliczenie zalicza ten rozdział i wszystkie wcześniejsze, otwiera kolejny i kieruje tam przycisk Kontynuuj. Pominięte lekcje pozostają dostępne do ćwiczeń.

## Powtórki błędów
Zadanie, w którym się pomylisz, trafia do zakładki Powtórki i wraca następnego dnia. Po poprawnej odpowiedzi wraca po 3, a potem po 7 dniach. Trzecia poprawna powtórka usuwa je z listy, a pomyłka zaczyna od nowa. Liczba przy zakładce pokazuje zadania na dziś ze wszystkich widocznych kursów. Jedna powtórka ma najwyżej 20 zadań i daje 1 XP za zadanie.
- W muzyce wracają pojedyncze dźwięki z trzech pierwszych rozdziałów. Całe piosenki z błędami zostają na liście Lekcje z błędami.
- Błędy z testu na przeskoczenie trafiają do powtórek tylko po zdanym teście.
- Powtórki nie są zgłaszane Strażnikowi, więc nie dają dodatkowych minut.
- Lista jest w skok-postep.json i w kopii postępu (pole rev). Błędy sprzed wersji 3.8 nie mają zapisanych zadań, dlatego są tylko na liście lekcji.

## Muzyka
Muzyka jest zawsze widoczna na ścieżce nauki. Klawisze grają nagrane próbki pianina. Na iOS dźwięk działa także przy włączonym przełączniku wyciszenia i nie zatrzymuje muzyki z innych aplikacji. Wybierz Zagraj piosenkę albo Wolna gra, gdzie możesz grać bez zadań. Przy każdej piosence główny przycisk (fioletowy) to W rytmie, a biały to gra we własnym tempie. Lekcja W rytmie: paski nut przesuwają się do zielonej linii, a klawisz trzeba dotknąć, gdy pasek jej dotknie. Metronom odlicza 4 uderzenia. Trafienie liczy się w oknie 0,22 sekundy, a na końcu aplikacja pokazuje procent poprawności i najlepszy wynik. Do zaliczenia potrzeba 50%. Pasek nut przewija się podczas odsłuchu oraz po każdym prawidłowym klawiszu. Tempo dotyczy odsłuchu. W pozostałych lekcjach liczy się kolejność białych klawiszy. Melodie pochodzą z dawnych wydań w domenie publicznej lub z tradycji ludowej i są uproszczone do jednej linii w C-dur.
- Frère Jacques, J. B. Weckerlin, Chansons et rondes enfantines, XIX wiek, oznaczenie ostatniego G przeniesione o oktawę.
- Ah, vous dirai-je, maman, temat KV 265 Mozarta, Breitkopf i Härtel 1878.
- Oda do radości, fragment finału IX Symfonii Beethovena, Schott 1826.
- Wlazł kotek na płotek, polska piosenka ludowa.
- Mary Had a Little Lamb, melodia Lowella Masona do wiersza Sarah Josepha Hale, 1830.
- Jingle Bells (refren), James Lord Pierpont, One Horse Open Sleigh, Oliver Ditson 1857.
- Hot Cross Buns, angielska rymowanka uliczna z XVIII wieku.
- London Bridge Is Falling Down, angielska piosenka ludowa, Gammer Gurton’s Garland 1784.
- Row, Row, Row Your Boat, amerykański kanon z XIX wieku, metrum 6/8 zapisane ćwierćnutami i ósemkami.
- When the Saints Go Marching In, tradycyjny spiritual.
- Au clair de la lune, francuska piosenka z XVIII wieku, dwa pierwsze wersy bez części środkowej.
- Wiegenlied op. 49 nr 4 Johannesa Brahmsa, N. Simrock 1868.
- Poranek z suity Peer Gynt nr 1 op. 46 Edvarda Griega, 1888, początkowy temat fletu w C-dur.
- Oh! Susanna Stephena Fostera, 1848, zwrotka.
- Old MacDonald Had a Farm, amerykańska piosenka ludowa.
- This Old Man, angielska wyliczanka, English Folk-Songs for Schools 1906.
- Kum ba yah, spiritual spisany w latach 20. XX wieku.

## Matematyka · beta
Kurs jest włączony od razu, a w Profil › Ustawienia można go ukryć przełącznikiem Matematyka · beta. Moduł ma 100 lekcji w 20 rozdziałach: od dodawania i tabliczki mnożenia przez kolejność działań, ułamki zwykłe i dziesiętne, procenty, liczby ujemne, podzielność (NWD i NWW), jednostki, obwód i pole, kąty, proste równania, potęgi i pierwiastki, średnią i medianę po zadania tekstowe. Liczby ujemne są zawsze w zadaniach z wyborem, bo klawiatura liczbowa iOS nie ma minusa. Każdy rozdział kończy sprawdzian. Zadania i odpowiedzi wylicza skrypt mat.py, więc wyniki są zawsze poprawne. W zadaniach z wpisywaniem liczy się dokładna liczba: 1,5 i 1.5 są uznawane, literówki nie. Na iOS 12.2 i nowszych pojawia się klawiatura numeryczna.

## Kursy z AI · eksperyment
Po włączeniu w Profil › Ustawienia › Kursy z AI w Moich kursach CSV pojawia się karta Utwórz kurs z AI. Wybierz dostawcę, wpisz własny klucz API, model, temat i poziom, a Skok poprosi model o kurs w formacie CSV i zaimportuje go jak zwykły plik.
- OpenRouter: wszystkie modele tekstowe z openrouter.ai. Lista wczytuje się sama po otwarciu karty (bez klucza) i odświeża co tydzień albo przyciskiem Odśwież listę modeli. Popularne modele są na górze. Klucz sk-or-….
- W polu Inny model można wpisać dowolne ID modelu, które ma pierwszeństwo przed listą.
- Claude API (Anthropic): domyślnie claude-opus-5-5, do wyboru też Sonnet i Haiku albo pełna lista z /v1/models. Zapytania mają włączoną zapasową obsługę odmów po stronie serwera (fallbacks: default).
- Prompt systemowy (AI_SYSTEM w ai.js) prosi model o kurs w formacie JSON z typami zadań wybor, wpisz i kolejnosc oraz zasadami treści dla dzieci. Skok poprawia typowe błędy odpowiedzi: CSV z brakującymi kolumnami, puste nazwy, blok kodu, uciętą odpowiedź (zostają pełne lekcje) i wybór bez dwóch różnych błędnych odpowiedzi (zamienia się w wpisywanie lub układanie).
- Cel Naucz się kompletnie na sprawdzian (AI_EXAM w ai.js): podaj temat i opcjonalnie wklej zakres od nauczyciela lub notatki. AI rozdziela wszystkie zagadnienia na lekcje, każde z teorią i co najmniej dwoma zadaniami, i dodaje rozdział Sprawdzian próbny. Nazwa kursu zaczyna się od „Sprawdzian:”.
- Darmowe modele: np. z-ai/glm-5.3:free, google/gemma-4-31b-it:free albo openrouter/free (potrzebny darmowy klucz OpenRouter). Gdy model ma mniejszy limit odpowiedzi, Skok ponawia zapytanie z mniejszym limitem.
- Klucz API zostaje tylko w pamięci tej aplikacji na urządzeniu (localStorage skokAI). Nie trafia do skok-postep.json ani do kopii postępu. Temat kursu jest wysyłany bezpośrednio do wybranego dostawcy, a koszt nalicza Twoje konto u niego.
- Gdy model zwróci niepoprawny plik, trafia on do pola tekstowego, gdzie można go poprawić i zaimportować ręcznie.

## Strażnik
Strażnik to tweak kontroli rodzicielskiej na iPadzie z jailbreakiem (repozytorium juliankaluga27-ux/Straznik, od wersji 1.7.0). Za naukę w Skoku daje dziecku dodatkowe minuty. Skok tylko zgłasza zdarzenia i pokazuje nagrody, a liczbę minut, limity i zasady ustala admin w Strażniku.

- Zdarzenia: po każdym ukończeniu Skok dopisuje zdarzenie do pliku `straznik-zdarzenia.json` (format `straznik-events-1`) w tym samym folderze Dokumenty co `skok-postep.json`. Typy to `lesson` (zwykła lekcja w dowolnym kursie, W rytmie od 50%), `exam` (sprawdzian rozdziału, `passed` tylko od 80% poprawnych za pierwszym razem) i `skok` (zdany test na przeskoczenie). Plik trzyma ostatnie 100 zdarzeń. Każde ukończenie ma nowe `id`, także powtórka lekcji. Zdarzenie powstaje dopiero po zapisaniu postępu.
- Zapis: strona wysyła cały plik przez `webkit.messageHandlers.straznik`, a kod natywny zapisuje go atomowo i wysyła powiadomienie Darwin `pl.juliankaluga.straznik/skok`. Bez powiadomienia Strażnik i tak sprawdza plik co 3 sekundy.
- Nagrody: Strażnik odpowiada w `straznik-nagrody.json` (format `straznik-rewards-1`). Przy starcie Skok wczytuje go jako `window.STRAZNIK_NAGRODY`, a po zgłoszeniu sprawdza go co sekundę przez 8 sekund i przekazuje zmiany do `straznikUpdate`. Na ekranie wyniku pojawia się „🛡 Strażnik sprawdza…”, a potem „🛡 Strażnik: +5 min”, „Dzisiejsze nagrody już zebrane” albo „Za powtórkę dziś bez nagrody”. Pozostałe statusy niczego nie pokazują. W Profilu karta „🛡 Nagrody Strażnika” pokazuje dzisiejsze minuty z limitem i zasady.
- Gdy pliku nagród nie ma albo nagrody są wyłączone, integracji nie widać. W wersji w przeglądarce Skok niczego nie zgłasza. Format `skok-postep.json` i kopia postępu się nie zmieniły (lista zdarzeń jest osobno w localStorage).

## Urządzenia i ekran
Aplikacja działa w pionie i w poziomie. Na iPadzie obsługuje wszystkie cztery orientacje. Na iPhonie w poziomie tekst nie powiększa się po obrocie, treść omija wycięcie ekranu, a dolny pasek jest niższy. Układ mieści się na ekranach od iPhone'a 5 i iPoda touch 5 w poziomie (568 × 320) po duże iPady. Na urządzeniach bez iOS 9 lub bez jailbreaku otwórz wersję w przeglądarce: https://juliankaluga27-ux.github.io/Skok/Skok.html. Na Androidzie, komputerze i w Safari możesz dodać ją do ekranu głównego. Działa wtedy jak aplikacja, również offline.

## Instalacja
Strona z przyciskami do wszystkich menedżerów: https://juliankaluga27-ux.github.io/Skok/

- Cydia, Sileo, Zebra, Installer: dodaj źródło `https://juliankaluga27-ux.github.io/Skok/` i zainstaluj pakiet Skok. Menedżer sam wybierze wariant dla architektury.
- KSign, ESign, Feather, AltStore, SideStore: dodaj źródło aplikacji `https://juliankaluga27-ux.github.io/Skok/apps.json`. Scarlet: `https://juliankaluga27-ux.github.io/Skok/scarlet.json`.
- TrollStore: otwórz `Skok-3.1-TrollStore.tipa` z wydania lub ze strony.
- Komputer: pobierz IPA z zakładki Releases i podpisz go np. w Sideloadly albo AltServer.

## Zgodność
| System i urządzenie | Jailbreak lub narzędzie | Typ | Plik |
|---|---|---|---|
| iOS 9.0–10.3.4, 32 bity (A5–A6) | Phœnix, Home Depot, h3lix, p0laris, openpwnage, Pangu 9 | rootful | Legacy-ARMv7.deb |
| iOS 9.0–10.3.3, 64 bity (A7–A10) | Pangu 9, Pangu 9.3, Yalu102, doubleH3lix, Meridian | rootful | Legacy-ARMv7.deb |
| iOS 11.0–14.8.1 (A7–A14) | Electra, unc0ver, checkra1n, Chimera, Odyssey, Taurine | rootful | Modern-rootful.deb |
| iOS 15–16, palera1n z opcją -f | palera1n rootful (A8–A11) | rootful | Modern-rootful.deb |
| iOS 15–18 rootless | Dopamine, palera1n, XinaA15, NathanLR, Serotonin | rootless, /var/jb | Modern-rootless.deb |
| iOS 15–17 roothide | Dopamine RootHide, Bootstrap | roothide | Modern-roothide.deb |
| iOS 14.0–16.6.1, 16.7 RC, 17.0 | TrollStore 2 | bez jailbreaku | TrollStore.tipa |
| iOS 11 i nowsze | KSign, ESign, Feather, Scarlet, AltStore, SideStore | bez jailbreaku | Modern-ARM64-unsigned.ipa |

Wariant Legacy to ARMv7 z minimalnym iOS 9.0. Od iOS 11 system nie uruchamia kodu 32-bitowego, więc pakiet Legacy ma zależność `firmware (<< 11.0)`. Wariant Modern to ARM64 z minimalnym iOS 11.0. Działa też na układach arm64e (A12 i nowsze). Na iOS 11–13 ekran startowy pochodzi z UILaunchImages, a od iOS 14 z UILaunchScreen.

| Plik | Architecture | Ścieżka |
|---|---|---|
| Legacy-ARMv7.deb | iphoneos-arm | /Applications |
| Modern-rootful.deb | iphoneos-arm | /Applications |
| Modern-rootless.deb | iphoneos-arm64 | /var/jb/Applications |
| Modern-roothide.deb | iphoneos-arm64e | /Applications w jbroot |

Pliki DEB i .tipa mają podpis ad hoc: ARMv7 SHA-1 (CodeDirectory 0x20200), ARM64 SHA-256 (0x20400, exec segment). Jailbreak dopisuje go do trust cache. Pliki IPA są niepodpisane. KSign, ESign, AltStore i inne narzędzia podpisują je własnym certyfikatem. Nie testowano z fizycznym iOS. Wersję HTML można uruchomić na komputerze w przeglądarce z JavaScript.

## Budowanie
Na Linuksie z Pythonem 3 zainstaluj ziglang==0.13.0 i Pillow. Nagrania w katalogu audio są w repozytorium. Po dodaniu zdań do en.txt uruchom `python voice.py KATALOG_MODELU` (kokoro-onnx, soundfile i FFmpeg, pliki kokoro-v1.0.onnx i voices-v1.0.bin z wydań kokoro-onnx). Skrypt nagra tylko nowe zdania. Uruchom kolejno:
- `python piano.py` (numpy i FFmpeg) tworzy próbki pianina w audio, są już w repozytorium,
- `sh build.sh` tworzy IPA i wersję HTML,
- `python package.py` podpisuje i tworzy cztery DEB oraz .tipa,
- `python make_repo.py` tworzy w katalogu site repo APT, źródło aplikacji i stronę,
- `python verify.py` (lief i unicorn) emuluje start aplikacji z zastępczymi wywołaniami UIKit, które jak prawdziwe biblioteki Apple niszczą rejestry ulotne (r9 na armv7, x9–x18 na arm64), sprawdza podpisy, ścieżki i sumy kontrolne repo,
- `python check.py` i `python check_powtorki.py` (playwright, ścieżka do Chromium w zmiennej CHROME) testują interfejs i powtórki błędów.

Commit na main z `[cydia-release]` w opisie, tag `v*` albo ręczne uruchomienie z opcją release publikuje wydanie i stronę. Przed pierwszą publikacją włącz Pages: Settings → Pages → Source: GitHub Actions.

- https://ios.cfw.guide/types-of-jailbreak/
- https://ios.cfw.guide/get-started/select-ipad-mini/
- https://support.apple.com/en-euro/guide/iphone/iph9385bb26a/ios
- https://theos.dev/docs/rootless
