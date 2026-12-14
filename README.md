# Skok 3.0 beta
131 lekcji razem ze sprawdzianami i zadaniami praktycznymi. Angielski ma 55 lekcji i sprawdzianów w 11 rozdziałach. Domyślnie jest to jedyny widoczny kurs. Postęp jest lokalny. Aktualizacja z takim samym identyfikatorem i podpisem może zachować wcześniejsze dane. Odinstalowanie może usunąć postęp i importy.

## Dodawanie materiałów
Otwórz Moje kursy CSV. Wybierz plik lub wklej tekst wraz z pierwszym wierszem. Kliknij Importuj kursy. W systemie iOS 9 dostępność wyboru pliku zależy od urządzenia. Jeśli okno się nie pojawi, użyj pola tekstowego. Import tworzy osobny kurs i zachowuje wcześniejsze wersje. Skok-przyklad.csv dodaje dwie lekcje hiszpańskiego. Skok-kursy.csv to edytowalna wersja tekstowa angielskiego i jailbreaku. Import tych dwóch kursów jest opcjonalny. Nie zawiera odtwarzacza muzyki ani automatycznego treningu par.
Zapisuj jako UTF-8 z przecinkiem lub średnikiem. Zachowaj nagłówek i dziewięć kolumn. Kolejność wierszy ustala kolejność ćwiczeń. Pola z separatorem lub przejściem do nowej linii otocz podwójnymi cudzysłowami. Wewnętrzny cudzysłów zapisz dwukrotnie. Każda lekcja potrzebuje teorii w pierwszym wierszu.
- wybor wymaga poprawnej odpowiedzi i dwóch różnych błędnych opcji.
- wpisz porównuje odpowiedź ze wzorem po pominięciu wielkości liter i podstawowej interpunkcji. Synonimy mogą nie zostać uznane.
- kolejnosc dzieli poprawną odpowiedź na wyrazy rozdzielone spacjami.
Dla dwóch ostatnich typów zostaw obie opcje puste. Limit importu wynosi 1500 zadań i 900 000 znaków. Zachowaj pliki CSV jako kopię.

## Angielski
Wybierz przycisk Odtwórz lub Wolniej i wpisz usłyszane zdanie. Nagrania z głosem syntetycznym US English są dołączone do aplikacji. Lekcje obejmują dwa dyktanda. Przy testach na przeskoczenie potrzeba 8 z 10 poprawnych odpowiedzi przy jednej próbie na zadanie. Zaliczenie oznacza pominięcie pozostałych lekcji w danym rozdziale, otwiera kolejny i kieruje tam przycisk Kontynuuj. Pominięte lekcje pozostają dostępne do ćwiczeń.

## Ukryte funkcje
Wybierz Profil, Ustawienia i przełącznik Muzyka · alfa. Aby odkryć kurs jailbreaku, dotknij logo Skok 7 razy z rzędu. Kurs można ponownie ukryć w ustawieniach.

## Muzyka
Wybierz Muzyka i Zagraj piosenkę. Pasek nut przewija się podczas odsłuchu oraz po każdym prawidłowym klawiszu. Tempo dotyczy odsłuchu. Aplikacja sprawdza kolejność białych klawiszy, bez pomiaru rytmu. Melodie edukacyjne pochodzą z dawnych wydań w domenie publicznej i są uproszczone do jednej linii w C-dur.
- Frère Jacques, J. B. Weckerlin, Chansons et rondes enfantines, XIX wiek, oznaczenie ostatniego G przeniesione o oktawę.
- Ah, vous dirai-je, maman, temat KV 265 Mozarta, Breitkopf i Härtel 1878.
- Oda do radości, fragment finału IX Symfonii Beethovena, Schott 1826.

## Pakiety
Obie paczki są niepodpisane. Do instalacji na zwykłym urządzeniu potrzebny jest odpowiedni podpis i profil. Nie testowano z fizycznym iOS. Wersję HTML można uruchomić na komputerze w przeglądarce z JavaScript.
Na Linuksie z Pythonem 3 zainstaluj ziglang==0.13.0 i Pillow. Do ponownego wygenerowania nagrań potrzebujesz FFmpeg z filtrem flite. Uruchom sh build.sh. Test verify.py wymaga lief i unicorn. Emuluje sekwencję startową z zastępczymi wywołaniami UIKit. Test check.py wymaga playwright i ścieżki do Chromium w zmiennej CHROME.
Materiały edukacyjne o jailbreaku nie wykonują operacji systemowych.
- https://ios.cfw.guide/types-of-jailbreak/
- https://ios.cfw.guide/get-started/select-ipad-mini/
- https://support.apple.com/en-euro/guide/iphone/iph9385bb26a/ios
- https://theos.dev/docs/rootless
