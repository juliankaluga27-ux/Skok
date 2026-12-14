# Skok 1.0 beta
Wersja Modern jest przeznaczona dla ARM64 od iOS 15, Legacy dla ARMv7 od iOS 9 (w tym iPada mini 1 z 9.3.5). Obie paczki są niepodpisane. Do instalacji na zwykłym urządzeniu wymagają podpisu i profilu odpowiedniego dla urządzenia. Nie sprawdzono na fizycznym sprzęcie. Brak konta i synchronizacji. Przy odinstalowaniu można utracić postępy. Na komputerze otwórz index.html w przeglądarce z włączonym JavaScript.

## Budowanie
Na Linuksie z Pythonem 3 zainstaluj ziglang==0.13.0 i Pillow. Uruchom sh build.sh. Plik make.py łączy treść kursów i ui.html. Skrypt pack.py pakuje kod startowy Mach-O i lokalne zasoby. Nie jest potrzebne pobieranie SDK. Do testu verify.py potrzebne są lief i unicorn. Test podstawia funkcje systemowe i sprawdza sekwencję wywołań, nie uruchamia UIKit. Test check.py wymaga playwright i przeglądarki Chromium pod ścieżką ./chrome. Uruchomienie testu odtwarza też ikonę z grafiki interfejsu.

## Materiały
Treści edukacyjne o jailbreaku nie wykonują operacji systemowych. Zgodność i ryzyko należy sprawdzać osobno dla każdego urządzenia.
- https://ios.cfw.guide/types-of-jailbreak/
- https://ios.cfw.guide/get-started/select-ipad-mini/
- https://support.apple.com/en-euro/guide/iphone/iph9385bb26a/ios
- https://theos.dev/docs/rootless
- Muzyka obejmuje pojedyncze dźwięki ćwiczeniowe i fragment tematu finału IX Symfonii Beethovena op. 125, Schott, Moguncja 1826, transpozycja do C-dur, tempo dowolne. https://imslp.org/wiki/Symphony_No.9,_Op.125_(Beethoven,_Ludwig_van)
