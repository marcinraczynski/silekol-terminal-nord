# Wdrożenie odświeżonego layoutu – instrukcja dla dewelopera

Prototyp jest statyczny (wygenerowany z Twojego eksportu Simply Static), ale klasy, struktura menu, `data-barba`, `data-nav`, `data-burger` i przestrzenie nazw (`homepage`, `flex`, `offer`, `post`, `contact`, `text`) zostały zachowane. Skompilowany JS (`dist/assets/main-*.js`) działa bez zmian.

## Pliki

```
redesign/
  silekol/                         prototyp – otwórz silekol/index.html (działa też z dysku)
  zrodla-css/app.css               → src/styles/app.css
  zrodla-css/css/_header.css       → src/styles/css/  (podmiana)
  zrodla-css/css/_footer.css       → nowy
  zrodla-css/css/_components.css   → nowy
  zrodla-css/css/_timeline.css     → nowy
  zrodla-css/css/_wysiwyg.css      → podmiana
  zrodla-css/css/_text.css         → podmiana
  zrodla-css/css/_fonts.css        → podmiana (ścieżki względne)
  zdjecia-stn/                     → wp-content/uploads (zdjęcia klienta 960 i 1920 px)
  build/                           skrypt, którym generowany jest prototyp (podgląd znaczników)
```

Markup każdej sekcji najprościej skopiować z HTML prototypu (`silekol/<strona>/index.html`) – ścieżki są tam względne (`../`), w Blade wracają do `home_url()` / pól ACF.

## Tokeny (app.css → @theme)

Nazwy `main`, `accent`, `muted`, `text-3xl/sm/md` zostały – istniejące klasy nadal działają. `muted` zmienione z #878787 na #5b6b7c (kontrast). Nowe: `navy`, `navy-900`, `sea`, `ink`, `mist`, `line`, `mint`, `--radius-signature`, `--shadow-card`, `--shadow-lift` oraz zmienne CSS `--gradient-brand`, `--gradient-deep`, `--gradient-green`. Kontener: `--container-max-width: 1200px` + nowa klasa `site-container` (zamiast powtarzanego `w-[calc(100%-2rem)] max-w-[1164px]`).

Usunięty globalny hover `opacity: .82` na wszystkich linkach – każdy komponent ma własny stan hover.

## Header (partial header)

1. Nad dotychczasowym kontenerem dochodzi `.topbar` (adres, e-mail, Dokumenty, Grupa Silekol, `.social`). Linki social do ACF Options.
2. Kontener: `md:min-h-[120px]` → `md:min-h-[84px]`, logo dostaje klasę `site-header__logo`.
3. Po `wp_nav_menu` wewnątrz `div.min-h-0` dodaj `.nav-extra` (widoczny tylko na mobile).
4. **W panelu WP › Menu:**
   - „Przeładunki” URL → `/oferta/#przeladunki`, „Towary” → `/oferta/#towary`,
   - „Panel Klienta” → Klasy CSS: `menu-item--cta`,
   - „O Firmie” → „O firmie”.

## Linki z kotwicą a Barba

Barba nie przewija do `#kotwicy` po przejściu. W prototypie linki z `#` mają `data-barba-prevent`. W docelowym kodzie lepiej w `enter` po przejściu zrobić `document.querySelector(location.hash)?.scrollIntoView()`.

## Nowe / zmienione partiale

| Partial | Klasy | Dane |
|---|---|---|
| Nagłówek podstrony | `page-hero` (+ `--image` z `img.page-hero__bg`, + `--product` z `.page-hero__media`), `breadcrumbs`, `eyebrow eyebrow--light`, `h-page`, `page-hero__lead` | tytuł, eyebrow, lead, opcjonalnie obraz (ACF) |
| Hero strony głównej | `hero`, `hero__bg`, `hero__content`, `h-display`, `hero__actions`, `btn` | usunięte `logo-mark-1.svg` i `ship.svg` |
| Pasek liczb | `stats`, `stats--overlap`, `stat__value`, `stat__label` | repeater (wartość, opis) |
| Karty usług (home) | `service-card`, `chip-list`, `chip`, `link-arrow` | |
| Karty oferty | `offer-card` (+ `--wide`), `offer-card__media/body/title/arrow/text` | miniatura wpisu + excerpt |
| Szablon wpisu (usługa / towar) | `detail-layout`, `side-nav` (aktywny: `aria-current="page"`), `contact-card`, `callout` (dawny `post-summary`) | rodzeństwo z tej samej kategorii (`get_posts` po kategorii) |
| Historia | `timeline`, `timeline__item`, `timeline__date`, `timeline__title`, `timeline__body(--media)`, `timeline__figure`, ostatni: `timeline__item--final` + `timeline__card` | repeater ACF: data, tytuł, treść, zdjęcie, „etap końcowy” |
| Infrastruktura | `spec-grid`, `spec-card`, `spec-list` (dl), `capacity-grid`, `capacity(--accent)`, `table-card`, `data-table` | te same wiersze co dotychczasowe tabele ACF |
| Dokumenty | `doc-list`, `doc-item` | plik ACF + nazwa |
| Materiały | `video-card`, `sponsor-logos`, `sponsor-logo` | |
| Kontakt | `contact-grid`, `contact-panel`, `map-frame` | |
| Stopka | `cta-band` (bez strony Kontakt), `site-footer__main/brand/bottom`, `footer-title`, `footer-links`, `footer-contact` | menu w stopce lub ACF Options |

Pomocnicze: `section`, `section--mist`, `section-head(--row)`, `h-section`, `h-card`, `lead`, `media-frame`, `feature-list`, `wysiwyg--light`.

## Do usunięcia z widoków
- `logo-mark-1.svg` jako tło (hero, historia, infrastruktura, dokumenty, materiały), `gray-bg.svg` (oferta, kontakt), `ship.svg` w hero.
- Pigułki `rounded-tl-full rounded-br-full bg-[#80b4d7]` w tabelach.

## Inne
- `<html lang="pl-PL">`, tytuł witryny „Silekol Terminal Nord”.
- `_fonts.css`: zamiast `http://silekol.local/.../@/src/fonts/` ścieżka `../../fonts/` (Vite ją rozwiąże). ExtraBold jako `font-weight: 800`.
- Tytuł strony „Oferta” zostaje jako `h1.sr-only` (jak było), w hero jest `<p class="h-page">`.
