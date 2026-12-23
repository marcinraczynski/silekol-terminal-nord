# Google Analytics na silekolnord.pl: instrukcja dla deva

Konto GA4 i kontener Google Tag Manager są gotowe i opublikowane. Na stronie trzeba wstawić jeden kod i podpiąć baner zgód.

| Co | Wartość |
|---|---|
| Kontener Google Tag Manager (ten wstawiamy) | `GTM-N6GLKXVD` |
| Identyfikator GA4 (już ustawiony w kontenerze) | `G-G61W9R1YWP` |

## 1. Kod na stronie

W `<head>` każdej podstrony, możliwie najwyżej, w tej kolejności:

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    analytics_storage: 'denied',
    wait_for_update: 500
  });
  gtag('js', new Date());
</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-N6GLKXVD"></script>
```

- To nowy format kodu Google, przepisany z panelu i uzupełniony o domyślną odmowę zgód.
- Nie dodawaj osobno `gtag('config', 'G-G61W9R1YWP')` ani wtyczki do GA4, bo wizyty mogą liczyć się podwójnie.
- Kod włącz tylko na silekolnord.pl, nie na wersji testowej.

## 2. Baner zgód

Prototyp nie ma banera, więc trzeba go dodać (wtyczka z obsługą Google Consent Mode v2). Przyciski zgody i odmowy mają być równorzędne, a wybór ma dać się później zmienić.

Po zgodzie na statystyki, a także przy każdym kolejnym wejściu osoby, która już się zgodziła, strona wywołuje:

```js
gtag('consent', 'update', { analytics_storage: 'granted' });
```

Zwykle robi to sama wtyczka. Jeśli ustawia też wartości domyślne, usuń blok `consent default` z kodu powyżej, żeby nie było go dwa razy.

## 3. Co jest mierzone

- Automatycznie: wyświetlenia stron, przewinięcia, kliknięcia wychodzące, pobrania plików (PDF-y), odtworzenia osadzonych filmów z YouTube.
- `klik_telefon` i `klik_email`: kliknięcia w linki `tel:` i `mailto:`, oznaczone jako kluczowe. Linki muszą zostać zwykłymi `<a href="tel:...">` i `<a href="mailto:...">`.
- Przejścia Barba: GA4 ma mierzyć zmiany adresu w historii przeglądarki, więc nie wysyłaj `page_view` ręcznie. Tego na prototypie nie sprawdzono, bo Barba jest tam wyłączona.

## 4. Sprawdzenie po wdrożeniu

1. Przed zgodą w przeglądarce nie ma ciasteczek `_ga`.
2. Po zgodzie pojawiają się `_ga` i `_ga_G61W9R1YWP`.
3. W GA4, w raporcie czasu rzeczywistego, widać wejście oraz kliknięcia w telefon i e-mail.
4. Przejście między podstronami daje jedno `page_view`, a nie dwa.

Testuj bez blokera reklam.
