# Silekol Terminal Nord: zmiany dla dewelopera, 23.12.2026

Ta paczka zastępuje poprzednią (`…_2026-12-18_v3.zip`). Poniżej jest wszystko, co zmieniło się od tamtej wersji. Pełny opis wdrożenia layoutu jest w `WDROZENIE-DEV.md`.

Podgląd: https://marcinraczynski.github.io/silekol-terminal-nord/ (to samo jest w `prototyp/index.html`).

## W skrócie

| # | Co | Gdzie |
|---|---|---|
| 1 | Usunąć „Panel Klienta”, dodać „Dokumenty”, „Kontakt” jako przycisk | menu główne, stopka |
| 2 | Usunąć „Dokumenty do pobrania” z górnego paska | top bar |
| 3 | Social: tylko LinkedIn i YouTube, z linkami | top bar, menu mobilne, stopka, Kontakt |
| 4 | Nowa lista dokumentów i pliki PDF | Dokumenty do pobrania |
| 5 | Nowe zdjęcie | Dokumenty do pobrania |
| 6 | Kronika TVP3 zamiast zdublowanego filmu | Materiały promocyjne |
| 7 | Kod Google i baner zgód | cała strona |
| 8 | Dwa pliki CSS | motyw |

## 1. Menu główne i stopka

WP › Wygląd › Menu:
- **Usuń** „Panel Klienta” (prowadził do silekol.pl). Usuń go też z dolnego paska **stopki**. Linki „Polityka prywatności” i „silekol.pl” zostają.
- **Dodaj** stronę „Dokumenty do pobrania” z etykietą **„Dokumenty”**, przed „Kontakt”.
- **„Kontakt”**: w polu „Klasy CSS” wpisz `menu-item--cta` (wcześniej miał ją „Panel Klienta”).

Kolejność: Firma, Oferta, Dokumenty, Kontakt (przycisk).

## 2. Górny pasek i menu mobilne

- Z prawej strony top baru znika „Dokumenty do pobrania”. Zostaje „Grupa Silekol” i ikony social. „Grupa Silekol” jest teraz widoczna także na tablecie (bez klasy `topbar__hide-md`).
- W dodatkach menu mobilnego (`.nav-extra`) zamiast linku do dokumentów jest telefon: `<a href="tel:+48695888550">`.

## 3. Social media

Bez Facebooka i Instagrama. Linki w czterech miejscach: top bar, menu mobilne, stopka, strona Kontakt.

- LinkedIn: https://www.linkedin.com/company/silekol/
- YouTube: https://www.youtube.com/@SilekolTerminalNord

## 4. Dokumenty do pobrania

Pliki są w `do-wgrania/wp-content/uploads/2026/12/dokumenty/`. Kolejność i nazwy na stronie:

| # | Nazwa na stronie | Plik |
|---|---|---|
| 1 | Terminal Information Booklet | `terminal-information-booklet.pdf` |
| 2 | Certyfikat GMP+ | `certyfikat-gmp.pdf` |
| 3 | Certyfikat GMP+ GMO | `certyfikat-gmp-gmo.pdf` |
| 4 | Certyfikat ISO 9001 | `certyfikat-iso-9001.pdf` |
| 5 | Ogólne Zasady Przeładunku i Składowania (OWS) | `ogolne-zasady-przeladunku-i-skladowania.pdf` |
| 6 | Regulamin Pracy Bocznicy | **pliku jeszcze nie ma** |
| 7 | Taryfa Opłat Portowych | `taryfa-oplat-portowych.pdf` |
| 8 | Informacja dla społeczeństwa | `informacja-dla-spoleczenstwa.pdf` |

- Te pozycje zastępują całą dotychczasową listę i linki do `blank.pdf`.
- Pozycja bez pliku to `<div class="doc-item">` zamiast `<a>`, z opisem „Dokument w przygotowaniu” i bez ikony pobierania.
- Pod nazwą jest typ i rozmiar, np. „PDF, 1,4 MB”.
- Lead pod tytułem strony: „Certyfikaty, regulaminy, taryfa opłat i informacje o terminalu.”

## 5. Zdjęcie na stronie dokumentów

Plik: `do-wgrania/wp-content/uploads/2026/12/stn/terminal-dron-1920.jpg` (jest też `-960`). Zastępuje `silekol-design-terminal-z-lotu-ptaka.jpg`.

```html
<div class="media-frame aspect-[4/5] max-lg:hidden">
  <img class="object-[53%_50%]" src="…/2026/12/stn/terminal-dron-1920.jpg" alt="Silekol Terminal Nord z lotu ptaka" loading="lazy" width="1920" height="1080">
</div>
```

`object-[53%_50%]` ustawia kadr na silos, trawnik i halę. Zdjęcie w 4000 px jest w `zdjecie-pelna-rozdzielczosc/`.

## 6. Materiały promocyjne

Dziś dwa razy jest osadzony ten sam film.

| Miejsce | Podpis | Link |
|---|---|---|
| 1 | Film promocyjny z otwarcia Silekol Terminal Nord | na razie bez zmian: https://youtu.be/l-KLoPVtl44 |
| 2 | Silekol Terminal Nord w Kronice TVP | **https://youtu.be/A4fMtQcRlaQ** |

Film nr 1 zostanie wkrótce wgrany na kanał klienta w nowej wersji. Link prześlemy osobno, wtedy trzeba go podmienić.

## 7. Google Analytics

Cała instrukcja jest w `ANALYTICS-DEV.md`. Najważniejsze:
- wstaw kod kontenera `GTM-N6GLKXVD` tylko na silekolnord.pl, nie na wersji testowej,
- dodaj baner zgód, bo prototyp go nie ma,
- nie dodawaj osobno identyfikatora `G-G61W9R1YWP`, jest już w kontenerze.

## 8. CSS

Od poprzedniej paczki zmieniły się dwa pliki w `zrodla-css/css/`:
- `_header.css`: ikona w przycisku menu (koperta zamiast osoby),
- `_components.css`: `.doc-item:hover` → `a.doc-item:hover`, żeby pozycja bez pliku nie reagowała na kursor.

## Wgrywanie plików

`do-wgrania/wp-content/uploads/` ma układ folderów WordPressa. Zawiera wszystkie zdjęcia, loga i dokumenty, także te z poprzedniej paczki. Nowe są tylko `2026/12/dokumenty/` i `2026/12/stn/terminal-dron-*.jpg`. Jeśli pola ACF wybierają pliki z biblioteki, dodaj je przez Media, bo pliki wgrane przez FTP się tam nie pojawią.

## Przed publikacją

- Prototyp ma `<meta name="robots" content="noindex, nofollow">` i skrypt wyłączający Barbę. Nie przenoś ich na produkcję.

## Dojdzie później

- link do nowej wersji filmu promocyjnego (punkt 6),
- Regulamin Pracy Bocznicy (punkt 4).
