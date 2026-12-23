# Wdrożenie odświeżonego layoutu – instrukcja dla dewelopera

Prototyp jest statyczny (wygenerowany z Twojego eksportu Simply Static), ale klasy, struktura menu, `data-barba`, `data-nav`, `data-burger` i przestrzenie nazw (`homepage`, `flex`, `offer`, `post`, `contact`, `text`) zostały zachowane. Skompilowany JS (`dist/assets/main-*.js`) działa bez zmian.

## Pliki

```
paczka/
  prototyp/                        prototyp – otwórz prototyp/index.html (działa też z dysku)
  zrodla-css/app.css               → src/styles/app.css
  zrodla-css/css/_header.css       → src/styles/css/  (podmiana)
  zrodla-css/css/_footer.css       → nowy
  zrodla-css/css/_components.css   → nowy
  zrodla-css/css/_timeline.css     → nowy
  zrodla-css/css/_wysiwyg.css      → podmiana
  zrodla-css/css/_text.css         → podmiana
  zrodla-css/css/_fonts.css        → podmiana (ścieżki względne)
  zdjecia-stn/                     → wp-content/uploads (zdjęcia klienta 960 i 1920 px + loga sponsorów)
  build/                           skrypt, którym generowany jest prototyp (podgląd znaczników)
```

Markup każdej sekcji najprościej skopiować z HTML prototypu (`silekol/<strona>/index.html`) – ścieżki są tam względne (`../`), w Blade wracają do `home_url()` / pól ACF.

## Tokeny (app.css → @theme)

Nazwy `main`, `accent`, `muted`, `text-3xl/sm/md` zostały – istniejące klasy nadal działają. `muted` zmienione z #878787 na #5b6b7c (kontrast). Nowe: `navy`, `navy-900`, `sea`, `ink`, `mist`, `line`, `mint`, `--radius-signature`, `--shadow-card`, `--shadow-lift` oraz zmienne CSS `--gradient-brand`, `--gradient-deep`, `--gradient-green`. Kontener: `--container-max-width: 1200px` + nowa klasa `site-container` (zamiast powtarzanego `w-[calc(100%-2rem)] max-w-[1164px]`).

Usunięty globalny hover `opacity: .82` na wszystkich linkach – każdy komponent ma własny stan hover.

## Header (partial header)

1. Nad dotychczasowym kontenerem dochodzi `.topbar` (adres, telefon, e-mail, Grupa Silekol, `.social`: tylko LinkedIn). Linki social do ACF Options.
2. Kontener: `md:min-h-[120px]` → `md:min-h-[84px]`, logo dostaje klasę `site-header__logo`.
3. Po `wp_nav_menu` wewnątrz `div.min-h-0` dodaj `.nav-extra` (widoczny tylko na mobile).
4. **W panelu WP › Menu:**
   - „Przeładunki” URL → `/oferta/#przeladunki`, „Towary” → `/oferta/#towary`,
   - usunąć „Panel Klienta” (także ze stopki), dodać stronę „Dokumenty do pobrania” z etykietą „Dokumenty” przed „Kontakt”,
   - „Kontakt” → Klasy CSS: `menu-item--cta`,
   - „O Firmie” → „O firmie”.

## Barba

- W prototypie Barba jest wyłączona skryptem `PREVIEW_JS` (wszystkie linki dostają `data-barba-prevent`), bo statyczny podgląd ma ścieżki względne, które psują się po podmianie kontenera. **Tego skryptu nie przenoś do motywu** – w WordPressie z absolutnymi URL-ami Barba działa normalnie.
- Barba nie przewija do `#kotwicy` po przejściu. W `enter` po przejściu dodaj `document.querySelector(location.hash)?.scrollIntoView()` (albo zostaw `data-barba-prevent` na linkach z `#`).

## Nowe / zmienione partiale

| Partial | Klasy | Dane |
|---|---|---|
| Nagłówek podstrony | `page-hero` (+ `--image` z `img.page-hero__bg`, + `--product` z `.page-hero__media`), `breadcrumbs`, `eyebrow eyebrow--light`, `h-page`, `page-hero__lead` | tytuł, eyebrow, lead, opcjonalnie obraz (ACF) |
| Hero strony głównej | `hero`, `hero__bg`, `hero__content`, `h-display`, `hero__actions`, `btn` | usunięte `logo-mark-1.svg` i `ship.svg`. Od 48rem wysokość `calc(100svh - var(--hero-offset))`, żeby pasek liczb mieścił się w oknie – przy zmianie wysokości topbaru/headera popraw `--hero-offset` |
| Pasek liczb | `stats`, `stats--overlap`, `stat__value`, `stat__label` | repeater (wartość, opis) |
| Karty usług (home) | `service-card`, `chip-list`, `chip`, `link-arrow` | |
| Karty oferty | `offer-card` (+ `--wide`), `offer-card__media/body/title/arrow/text` | miniatura wpisu + excerpt |
| Szablon wpisu (usługa / towar) | `detail-layout` z trzema dziećmi w tej kolejności: `aside.detail-layout__nav` (`side-nav`, aktywny `aria-current="page"`), `article.detail-layout__main` (treść, `callout` = dawny `post-summary`), `aside.detail-layout__aside` (`contact-card`) | od 80rem 3 kolumny (menu, opis, zapytanie), 64–80rem menu i zapytanie w lewej kolumnie, mobile: opis → zapytanie → menu (CSS `order`). Rodzeństwo z tej samej kategorii (`get_posts` po kategorii) |
| Historia | `timeline`, `timeline__item`, `timeline__date`, `timeline__title`, `timeline__body(--media)`, `timeline__figure`, ostatni: `timeline__item--final` + `timeline__card` | repeater ACF: data, tytuł, treść, zdjęcie, „etap końcowy” |
| Infrastruktura | `spec-grid`, `spec-card`, `spec-list` (dl), `capacity-grid`, `capacity(--accent)`, `table-card`, `data-table` | te same wiersze co dotychczasowe tabele ACF |
| Dokumenty | `doc-list`, `doc-item` | plik ACF + nazwa |
| Materiały | `video-card`, `sponsor-logos`, `sponsor-logo` (+ `--wide` dla logo poziomego) | kwadratowe kafle, logo wypełnia kafel (`object-fit: contain`). Pliki: `stn/pogon-szczecin.png`, `stn/chemik-police.png` |
| Kontakt | `contact-grid`, `contact-panel`, `map-frame` | |
| Stopka | `cta-band` (bez strony Kontakt), `site-footer__main/brand/bottom`, `footer-title`, `footer-links`, `footer-contact` | menu w stopce lub ACF Options |

Pomocnicze: `section`, `section--mist`, `section-head(--row)`, `h-section`, `h-card`, `lead`, `media-frame`, `feature-list`, `wysiwyg--light`.

## Do usunięcia z widoków
- `logo-mark-1.svg` jako tło (hero, historia, infrastruktura, dokumenty, materiały), `gray-bg.svg` (oferta, kontakt), `ship.svg` w hero.
- Pigułki `rounded-tl-full rounded-br-full bg-[#80b4d7]` w tabelach.

## Typografia
- Nagłówki mają `text-wrap: balance`, akapity i listy `text-wrap: pretty` (w `_components.css`).
- Jednoliterowe spójniki i przyimki (a, i, o, u, w, z) są w prototypie sklejane z następnym słowem przez `&nbsp;` (funkcja `typo()` w `build/build.py`). W WordPressie zrób to filtrem na `the_content` / `acf/format_value` (regex `(?<![\w&;])([aiouwzAIOUWZ]) ` → `$1&nbsp;`) albo wtyczką typu „Sierotki”.
- W nagłówku podstrony „O firmie” lead ma `<br class="max-md:hidden">` po „Portu Szczecin,”.

## Dane kontaktowe
- E-mail: snop@silekolnord.pl (domena silekolnord.pl, nigdzie „andreas.szczecin.pl”), telefon +48 695 888 550, adres ul. Nad Odrą 72, 71-820 Szczecin. W stopce adres w trzech liniach.
- Zdjęcie w historii: `stn/historia-terminal-*.jpg` (dawniej `historia-andreas-*`).

## Zdjęcia
- Zdjęcia terminalu w `zdjecia-stn/` (i panorama / widok z lotu ptaka z `2026/11`) mają już korektę jasności, ciepła i nasycenia – wgraj je zamiast obecnych. Packshoty produktów i archiwalne zdjęcie elewatora są bez zmian.

## Inne
- `<html lang="pl-PL">`, tytuł witryny „Silekol Terminal Nord”.
- `_fonts.css`: zamiast `http://silekol.local/.../@/src/fonts/` ścieżka `../../fonts/` (Vite ją rozwiąże). ExtraBold jako `font-weight: 800`.
- Tytuł strony „Oferta” zostaje jako `h1.sr-only` (jak było), w hero jest `<p class="h-page">`.

## Zmiany 23.12.2026 (feedback klienta)
- Menu: Firma, Oferta, Dokumenty, Kontakt (przycisk). „Panel Klienta” znika z menu i stopki.
- Social: tylko LinkedIn.
- Dokumenty do pobrania: 8 pozycji, nazwy i kolejność jak w prototypie; pliki w `uploads/2026/12/dokumenty/`. Pozycja bez pliku (Regulamin Pracy Bocznicy) to `<div class="doc-item">` z opisem „Dokument w przygotowaniu”, bez linku.
- Zdjęcie na stronie dokumentów: `stn/terminal-dron-1920.jpg` (kadr 4:5, `object-position: 53% 50%`).
- Zmienione pliki: `css/_header.css` (ikona przycisku), `css/_components.css` (`a.doc-item:hover`), nagłówek, stopka, `dokumenty-do-pobrania`.
- Google Analytics: osobna instrukcja `ANALYTICS-DEV.md` (kontener `GTM-N6GLKXVD` i baner zgód, tylko na silekolnord.pl). Prototyp nie ma ani kodu, ani banera.
- Materiały promocyjne: drugi film to teraz Kronika TVP3, https://youtu.be/A4fMtQcRlaQ (embed `A4fMtQcRlaQ`). Link do filmu promocyjnego zmieni się po publikacji nowej wersji na kanale klienta.
