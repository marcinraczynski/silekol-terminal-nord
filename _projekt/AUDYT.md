# Silekol Terminal Nord – audyt strony i kierunek odświeżenia

Data: 18.12.2026 · Materiał: paczka deva (eksport Simply Static z WordPressa, motyw TailBlade-WP: Tailwind 4 + Blade + Vite), zdjęcia klienta, dokument z tekstami koordynatora (Strona.docx), strony silekol.pl i andreas.szczecin.pl.

## 1. Co jest nie tak (stan obecny)

### Ogólne
- **Brak jednej skali typografii.** Nagłówki stron mają 48–96 px w cienkim kroju (font-light, szary #878787), a nagłówki sekcji raz 18 px bold, raz 32 px light. Strona „krzyczy” w złych miejscach i szepcze tam, gdzie powinna prowadzić.
- **Szary #878787 jako kolor tekstu i nagłówków** – za mały kontrast, wygląda „wyblakle” i nieprofesjonalnie.
- **Artefakty w tle:** ogromny znak logo „S” ucięty przy krawędzi (hero, historia, infrastruktura, dokumenty, materiały), szare tło z symbolem (oferta, kontakt), ikona statku w hero. Odciągają uwagę i wyglądają jak błąd.
- **Brak spójnego nagłówka podstron** – każda strona zaczyna się inaczej (raz zdjęcie, raz sam tekst, raz baner z logo).
- **Kolory użyte „plamami”** – pełny niebieski i pełny zielony blok obok siebie, bez przejścia i bez hierarchii.
- **Język strony `en-US`**, tytuły „Zboża – silekol”.

### Header i menu
- Ciężkie, niskokontrastowe menu z pionowymi kreskami między pozycjami, 120 px wysokości.
- Brak top bara, brak ikon social media, brak szybkiego kontaktu.
- „Panel Klienta” wygląda jak zwykła pozycja menu.
- Podmenu półprzezroczyste (bg-white/80) z dziwnym zaokrągleniem – nieczytelne na zdjęciu.
- „Przeładunki” i „Towary” w menu prowadzą do `#` (martwe linki).

### Logika podstron (najpoważniejszy problem)
- Na stronie głównej obie karty „Usługi” i „Towary” prowadzą do tej samej strony /oferta/.
- Na podstronach usług (Zboża, Pasza, Nawozy, Biomasa) nagłówkiem strony jest „Przeładunki”, a nie nazwa usługi – wszystkie 4 strony wyglądają identycznie.
- Z podstrony nie da się przejść do innej usługi ani wrócić do grupy – brak okruszków i nawigacji bocznej.
- „Firma” (O firmie) powiela hero strony głównej 1:1.

### Historia
- Brak osi czasu – etapy to luźne akapity z pogrubionym tytułem, jeden etap w niebieskim bloku, ostatni w zielonym banerze z tekstem wyśrodkowanym. Finał wygląda jak osobny baner, a nie zwieńczenie historii.

### Infrastruktura
- Tabele parametrów z „pigułkami” w nagłówkach, wyśrodkowane, drobne – trudno je czytać.
- Trzy różne tła (niebieskie, białe, zielone) bez logiki.

### Stopka
- Logo + jeden blok kontaktu, dużo pustej przestrzeni, brak nawigacji, brak polityki prywatności, telefon „0000 000 0000”.

### Treści i dane do uzupełnienia (nie jest to zadanie designu – lista dla koordynatora)
- **Kontakt: nagłówek „Andreas Sp. z o.o.”** – zmienione na „Silekol Terminal Nord”. Proszę potwierdzić pełną nazwę spółki i NIP (w docx: „pełny adres z NIP”, „e-faktura”).
- **E-mail snop@andreas.szczecin.pl** – domena Andreas. Zostawiony, bo to jedyny podany adres; warto przygotować adres w domenie Silekol Terminal Nord (np. biuro@/handel@).
- **Telefon 0000 000 0000** – placeholder w stopce.
- **Linki social media** – ikony są, adresy to `#` (do podania przez klienta).
- **Oba filmy** w Materiałach promocyjnych mają ten sam link YouTube.
- **Dokumenty do pobrania** – wszystkie prowadzą do blank.pdf.
- Polityka prywatności to wklejony PDF z łamaniami linii (`<br>` w środku zdań) – do przeformatowania w edytorze.
- Wersja EN/DE – silekol.pl ma przełącznik języków; tu jeszcze nie ma treści, więc przełącznika nie dodawałem.

## 2. Kierunek odświeżenia (ewolucja, nie rewolucja)

- **Ta sama marka:** logo, Open Sans, niebieski #005fab i zielony #00975f zostają. Dochodzi **morska paleta**: granat #0a2540 (top bar, stopka, nagłówki), morski #00799b jako środek **gradientu niebiesko-zielonego**, jasne tło #f2f6f9.
- **Zaokrąglony róg z logo „S”** (duży promień w prawym dolnym rogu) zostaje jako znak rozpoznawczy, ale w jednym, spokojnym rozmiarze na kartach i zdjęciach – zamiast logo w tle.
- **Jedna skala nagłówków:** display (hero), page (H1 podstron), section (H2), card (H3) + krótki „eyebrow” nad nagłówkiem (zielony, wersaliki, kreska w gradiencie).
- **Zdjęcia klienta** w hero, kartach i historii (nowy terminal z lotu ptaka, nabrzeże z dźwigiem, zbiorniki, magazyn, wagony z metanolem, archiwalny elewator, produkty na białym tle).

## 3. Co zostało zmienione

| Obszar | Zmiana |
|---|---|
| Top bar | Nowy granatowy pasek: adres, e-mail, „Dokumenty do pobrania”, link do Grupy Silekol, ikony LinkedIn / Facebook / Instagram / YouTube. Na mobile chowa się, a kontakt i social trafiają do menu. |
| Menu | Lżejsze (84 px), bez kresek, aktywna pozycja podkreślona gradientem, strzałki przy podmenu. Podmenu jako biała karta z cieniem; „Oferta” w dwóch kolumnach (Przeładunki / Towary). „Panel Klienta” jako przycisk w gradiencie. Martwe linki `#` → `/oferta/#przeladunki` i `/oferta/#towary`. |
| Strona główna | Hero ze zdjęciem nowego terminalu, eyebrow, H1 „Logistic Solutions for You.”, lead i dwa przyciski; bez znaku logo i ikony statku. Pasek liczb (1 mln+ t/rok, 120 mln zł, 28 000 m², 3×5 000 m³). Dwie karty usług z linkami do każdej podstrony (chipy). Sekcja „O terminalu” z ikonami transportu. |
| Nagłówek podstron | Jeden komponent `page-hero`: okruszki, eyebrow, H1, lead; tło w gradiencie granat → morski albo zdjęcie z ciemną nakładką. |
| Oferta | Sekcje z kotwicami `#przeladunki` i `#towary`; karty produktów na białym tle ze strzałką i jednym zdaniem opisu. |
| Podstrony usług i towarów | H1 = nazwa usługi, okruszki Oferta / Przeładunki / Zboża, zdjęcie produktu w hero. Panel boczny z listą usług z tej grupy (aktywna zaznaczona), linkiem do drugiej grupy i kartą „Zapytaj o ofertę”. Przy towarach dodatkowo zdjęcie z terminalu i zielona ramka „Dlaczego warto…”. |
| Historia | Pionowa oś czasu z kropkami i datami po lewej. Zdjęcia archiwalne przy etapach 1929–1935 i 1992. Ostatni etap (2026) to zielona karta wyrównana do lewej – linia kończy się na jej powiększonej kropce. |
| Infrastruktura | Parametry nabrzeży jako dwie karty (Snop N / Snop S), pojemności jako kafelki z dużymi liczbami (suma 28 000 m² wyróżniona), raty operacyjne jako czytelna tabela. |
| Dokumenty | Lista plików jako karty (ikona, nazwa, typ, przycisk pobierania). |
| Materiały promocyjne | Filmy w kartach obok siebie, sponsoring z logotypami w ramkach. |
| Kontakt | Karta z danymi Silekol Terminal Nord, przyciski „Napisz do nas” i „Wyznacz trasę”, mapa z zaokrąglonym rogiem. |
| Stopka | Pas CTA nad stopką (gradient), 4 kolumny: marka + social, Firma, Oferta, Kontakt; dolny pasek z polityką prywatności. |
| Technicznie | `lang="pl-PL"`, tytuły „… – Silekol Terminal Nord”, `theme-color`, poprawione ścieżki fontów, focus-visible, kontrast tekstu. |
