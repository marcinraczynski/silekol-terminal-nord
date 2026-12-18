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
- Ikony social w top barze i stopce to placeholdery (`#`), czekamy na adresy od klienta.
- Header: granatowy top bar (adres, e-mail, Dokumenty, Grupa Silekol, social LinkedIn/FB/IG/YT), menu 84 px, aktywna pozycja podkreślona gradientem, „Panel Klienta” jako przycisk (`menu-item--cta`), podmenu Oferta w 2 kolumnach.
- Logika: każda usługa/towar ma własną podstronę z H1 = nazwa, okruszkami i panelem bocznym (rodzeństwo + kontakt). Home i menu linkują do `/oferta/#przeladunki` i `/oferta/#towary`.
- Historia: pionowa oś czasu (linia po lewej, daty po lewej od linii na desktopie), finał 2026 = zielona karta wyrównana do lewej, linia kończy się na jej kropce.
- Stopka: pas CTA (oprócz Kontaktu) + 4 kolumny + dolny pasek.

## Stan prac
- [x] Audyt 15 podstron (AUDYT.md)
- [x] System wizualny i komponenty (zrodla-css)
- [x] Prototyp wszystkich podstron, zweryfikowany przy 1440 / 1024 / 820 / 390 px (bez błędów JS, brakujących assetów i poziomego przewijania; menu mobilne, podmenu, Barba i kotwice działają)
- [ ] Akceptacja Marcina / klienta
- [ ] Przeniesienie do Blade przez deva (WDROZENIE-DEV.md)
- [ ] Dane od klienta: e-mail w domenie STN, telefon, NIP, linki social, PDF-y dokumentów, drugi film, wersje językowe

## Podgląd online
- Osobne publiczne repo `marcinraczynski/silekol-terminal-nord` (GitHub Pages z main, katalog główny): https://marcinraczynski.github.io/silekol-terminal-nord/ (od 18.12.2026).
- Kopia także w prywatnym repo `marcinraczynski/projects` (PR #68), ale tam Pages jest wyłączone, bo repo jest prywatne.
- Prywatny artefakt Claude z prototypem: https://claude.ai/artifact/8rGCFNDyxvWBX4JNo6GW69 (bez mapy i YouTube).

## Jak odbudować prototyp
`build/make.sh` (wymaga Pythona 3, Node + tailwindcss 4, lucide-static, simple-icons) – generuje `out/silekol` z oryginalnego eksportu i `zrodla-css`.
