# CONTEXT – Silekol Terminal Nord (odświeżenie strony)

Ostatnia aktualizacja: 18.12.2026

## Projekt
- Klient: **Silekol Terminal Nord (STN)** – terminal przeładunkowy w Porcie Szczecin (ul. Nad Odrą 72), dawny terminal Andreas, część Grupy Silekol (silekol.pl).
- Nazwa w treściach: zawsze „Silekol Terminal Nord” (nie „Andreas”; „Andreas” tylko w historii jako nazwa spółki z 1992 r.).
- Zadanie: audyt + odświeżony layout (ewolucja), łatwy do przeniesienia do WordPressa (motyw TailBlade-WP: Tailwind 4 + Blade + Vite + Barba + GSAP).

## Pliki
- `silekol/` – oryginalny eksport Simply Static od deva (tryb dev Vite, bez plików .blade.php).
- `zdjecia/` – zdjęcia klienta (oryginały). `Strona.docx` – teksty koordynatora.
- `redesign/` – wynik: prototyp (`silekol/index.html`), źródła CSS, zdjęcia w rozmiarach web, skrypt generujący, AUDYT.md, WDROZENIE-DEV.md, zrzuty przed/po.
- `Kontekst/` – paczki archiwalne `Silekol_RRRR-MM-DD.zip`.

## Decyzje projektowe
- Zostają: logo, Open Sans, niebieski #005fab (`main`), zielony #00975f (`accent`).
- Nowa paleta morska: granat #0a2540 (`navy`), #061a2e (`navy-900`), morski #00799b (`sea`), tekst #1d2b3a (`ink`), tło #f2f6f9 (`mist`), linie #dde5ec (`line`), mięta #e6f4ee (`mint`); `muted` #5b6b7c.
- Gradienty: `--gradient-brand` (niebieski → morski → zielony, 110°), `--gradient-deep` (granat → morski, tła hero podstron i stopki), `--gradient-green` (finał historii, callouty).
- Znak rozpoznawczy: duży zaokrąglony prawy dolny róg (`--radius-signature: 3.5rem`) na zdjęciach i kartach. Bez logo „S” w tle i bez ikony statku.
- Skala nagłówków: `h-display` (hero), `h-page` (H1 podstron), `h-section` (H2), `h-card` (H3) + `eyebrow` (zielone wersaliki, BEZ kreski – Marcin: kreski kojarzą się z AI). Unikamy myślników (–) w nagłówkach i własnych tekstach.
- Hero strony głównej: oryginalna panorama terminalu (silekol-design-terminal-panorama.jpg) – klient ją lubi.
- Ikony social w top barze i stopce prowadzą do https://www.linkedin.com/company/silekol/ i https://www.youtube.com/@SilekolTerminalNord (adresy od Marcina 23.12). Facebook (23.12) i Instagram (18.12) usunięte decyzją Marcina. Klient chce linków do profili Silekolu – czekamy na adresy.
- Telefon: +48 695 888 550 (top bar, stopka, Kontakt). Domena: silekolnord.pl (e-mail snop@silekolnord.pl). Stara domena andreas.szczecin.pl nie występuje nigdzie.
- Hero strony głównej od tabletu: wysokość = okno minus header i wystająca część pasa liczb, żeby liczby były widoczne bez przewijania.
- Zdjęcia przy sekcjach wyrównane do górnej krawędzi H2 (nie eyebrow): Home „O terminalu”, tabela rat w Infrastrukturze. Firma: zdjęcie na wysokość kolumny tekstu, kadr przycinany od góry.
- Infrastruktura, Nabrzeże: wiersz 1 = nagłówek + opis | zdjęcie, wiersz 2 = dwa boksy Snop N / Snop S.
- Materiały promocyjne: loga sponsorów w dużych kwadratowych kaflach (pliki źródłowe są małe – ostrzejsze wersje SVG/PNG od klienta).
- Header: granatowy top bar (adres, telefon, e-mail, Grupa Silekol, social LinkedIn/YouTube), menu 84 px, aktywna pozycja podkreślona gradientem, pozycje: Firma, Oferta, Dokumenty, Kontakt; „Kontakt” jako przycisk (`menu-item--cta`); „Panel Klienta” usunięty z góry i stopki (23.12), podmenu Oferta w 2 kolumnach.
- Logika: każda usługa/towar ma własną podstronę z H1 = nazwa i okruszkami. Układ od 1280 px: 3 kolumny (menu podstron | opis | „Zapytaj o ofertę”), 1024–1279 px: menu i zapytanie w lewej kolumnie, telefon: opis, zapytanie, menu. Home i menu linkują do `/oferta/#przeladunki` i `/oferta/#towary`.
- Historia: pionowa oś czasu (linia po lewej, daty po lewej od linii na desktopie), finał 2026 = zielona karta wyrównana do lewej, linia kończy się na jej kropce.
- Typografia: jednoliterowe spójniki/przyimki (a, i, o, u, w, z) sklejane z następnym słowem (&nbsp;, funkcja typo() w build.py – w WP do zrobienia filtrem lub ręcznie w ACF), nagłówki `text-wrap: balance`, akapity `text-wrap: pretty`.
- Zdjęcia terminalu (bez packshotów produktów i bez archiwalnego elewatora) po korekcie „D” (jaśniej, minimalnie cieplej, lekko więcej nasycenia; wersja B+ była za żółta) – `foto/grade.py` preset 5, oryginały w `foto/oryginaly/` (18.12 wieczorem, wybór Marcina).
- Stopka: pas CTA (oprócz Kontaktu) + 4 kolumny + dolny pasek. Adres w stopce w 3 liniach (nazwa / ulica / kod i miasto).
- Prototyp: przejścia Barba wyłączone (względne linki psuły się po podmianie kontenera); w WordPressie zostają.

## Stan prac
- [x] Audyt 15 podstron (AUDYT.md)
- [x] System wizualny i komponenty (zrodla-css)
- [x] Prototyp wszystkich podstron, zweryfikowany przy 1440 / 1024 / 820 / 390 px (bez błędów JS, brakujących assetów i poziomego przewijania; menu mobilne, podmenu, Barba i kotwice działają)
- [ ] Akceptacja Marcina / klienta
- [ ] Przeniesienie do Blade przez deva (WDROZENIE-DEV.md)
- [x] Poprawki Marcina z 18.12 (runda 1)
- [x] Nowa domena silekolnord.pl
- [ ] Dane od klienta: e-mail w domenie STN, NIP, linki social, PDF-y dokumentów, drugi film, wersje językowe

## Podgląd online
- Osobne publiczne repo `marcinraczynski/silekol-terminal-nord` (GitHub Pages z main, katalog główny): https://marcinraczynski.github.io/silekol-terminal-nord/ (od 18.12.2026).
- Kopia także w prywatnym repo `marcinraczynski/projects` (PR #68), ale tam Pages jest wyłączone, bo repo jest prywatne.
- Prywatny artefakt Claude z prototypem: https://claude.ai/artifact/8rGCFNDyxvWBX4JNo6GW69 (bez mapy i YouTube).

## Jak odbudować prototyp
`build/make.sh` (wymaga Pythona 3, Node + tailwindcss 4, lucide-static, simple-icons) – generuje `out/silekol` z oryginalnego eksportu i `zrodla-css`.

## Feedback klienta 23.12.2026
- Wygląd zaakceptowany („bardzo ładnie, bardziej profesjonalny”).
- Dokumenty (folder `update/silekol/` na Macu): podpięte wszystkie 8 PDF-ów w `uploads/2026/12/dokumenty/` (Terminal Information Booklet, GMP+, GMP+ GMO, ISO 9001, OWS, Regulamin Pracy Bocznicy, Taryfa, Informacja dla społeczeństwa). GMP to dwa osobne certyfikaty, więc na liście jest 8 pozycji.
- Regulamin Pracy Bocznicy: opublikowana wersja ma trwale usunięty prywatny e-mail doradcy (str. 32) i autora z metadanych; oryginał w `update/silekol/` bez zmian.
- ISO (na ANDREAS), Taryfa i OWS (stary e-mail) zostają bez zmian, decyzja Marcina 23.12. Klient dośle kolejne dokumenty; na stronie ma być to, co przysyła.
- Wydajność przeładunku: klient potwierdził, że liczby na stronie i w OWS zostają bez zmian.
- Filmy: kanał https://www.youtube.com/@SilekolTerminalNord. Kronika TVP3 osadzona (`A4fMtQcRlaQ`). Film promocyjny nadal ze starego adresu (`l-KLoPVtl44`), nowy po publikacji z poprawionymi napisami.
- Zdjęcie na stronie dokumentów: `stn/terminal-dron` (dron 2.10.2026) z trawą uzupełnioną skryptem `foto/trawa.py` i korektą preset 5.
- Do dosłania: nowy link do filmu promocyjnego.
- Dane rejestrowe spółki (z dokumentów klienta): NIP 8510207856, REGON 810549800, KRS 0000109273. Na stronie ich jeszcze nie ma.
- Paczka dla deva `Silekol-Terminal-Nord_paczka-dev_2026-12-23.zip` wysłana przez Marcina 23.12 (zastępuje v3, zmiany w `README.md`). Osobno dosyłany jest `regulamin-pracy-bocznicy.pdf` (doszedł po wysłaniu). Zostaje link do nowego filmu promocyjnego.

## Google Analytics (23.12.2026)
- Konto GA4 „Silekol Terminal Nord”, usługa silekolnord.pl, na nowym koncie Google „Silekol”. GA4: `G-G61W9R1YWP`, kontener GTM: `GTM-N6GLKXVD` (na stronie wstawiamy tylko kontener).
- Ustawienia: Polska, zł, dane przez 14 miesięcy, udostępnianie danych Google wyłączone, kluczowe zdarzenia `klik_telefon` i `klik_email`.
- Instrukcja dla deva: `analytics/ANALYTICS-DEV.md`. Do zrobienia przez deva: kod i baner zgód. Polityka prywatności nie wymienia Google Analytics.
