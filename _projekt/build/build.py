#!/usr/bin/env python3
"""
Generuje prototyp odświeżonej strony Silekol Terminal Nord.
Wejście: oryginalny eksport (silekol/), nowe style (redesign-src/), zdjęcia (wp-content/uploads/2026/12/stn).
Wyjście: katalog OUT z kompletną, statyczną stroną (linki względne – działa z dysku i z serwera).
"""
import os, re, shutil, sys, html

SRC = sys.argv[1]          # oryginalny eksport
STYLES = sys.argv[2]       # redesign-src
OUT = sys.argv[3]
LUCIDE = '/home/user/tw/node_modules/lucide-static/icons'
THEME = 'wp-content/themes/TailBlade-WP'
JS = f'{THEME}/dist/assets/main-BpnDwTvT.js'
CSS = f'{THEME}/src/styles/css/build-preview.css'
IMG = '/wp-content/uploads/2026/12/stn'

# ---------------------------------------------------------------- ikony
def icon(name, cls=''):
    s = open(f'{LUCIDE}/{name}.svg').read()
    inner = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1).strip()
    inner = re.sub(r'\s*\n\s*', '', inner)
    c = f' class="{cls}"' if cls else ''
    return (f'<svg{c} xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')

import json, subprocess
SI = json.loads(subprocess.check_output(['node', '-e',
    "const s=require('/home/user/tw/node_modules/simple-icons');console.log(JSON.stringify({fb:s.siFacebook.path,ig:s.siInstagram.path,yt:s.siYoutube.path}))"]))
SI['li'] = ('M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414'
            'v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 '
            '2.062 2.062 0 0 1 0 4.125zM7.119 20.452H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 '
            '24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z')

def social(extra=''):
    items = [('li', 'LinkedIn', 'https://www.linkedin.com/company/silekol/'),
             ('yt', 'YouTube', 'https://www.youtube.com/@SilekolTerminalNord')]
    lis = ''.join(
        f'<li><a href="{u}" aria-label="Silekol Terminal Nord w serwisie {n}" target="_blank" rel="noopener">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{SI[k]}"/></svg></a></li>' for k, n, u in items)
    return f'<ul class="social {extra}">{lis}</ul>'

# ---------------------------------------------------------------- dane
ADDRESS = 'ul. Nad Odrą 72, 71-820 Szczecin'
EMAIL = 'snop@silekolnord.pl'
PHONE = '+48 695 888 550'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Nad+Odr%C4%85+72%2C+71-820+Szczecin'

PRZELADUNKI = [
    ('zboza', 'Zboża', 'Przeładunek i składowanie zbóż w relacjach morskich, kolejowych i drogowych.'),
    ('pasza', 'Pasza', 'Sprawna obsługa ładunków paszowych w krajowych i międzynarodowych łańcuchach dostaw.'),
    ('nawozy', 'Nawozy', 'Przeładunek i konfekcja nawozów, w tym linia do pakowania w worki Big Bag.'),
    ('biomasa-i-inne', 'Biomasa i inne', 'Drewno, trociny, zrębka i inne produkty biomasy, od nabrzeża aż po odbiorcę.'),
]
TOWARY = [
    ('mocznik', 'Mocznik', 'Nawóz azotowy i surowiec dla przemysłu chemicznego, drzewnego i automotive.', 'mocznik-magazyn'),
    ('metanol', 'Metanol', 'Kluczowy surowiec chemii przemysłowej, branży klejowej, drzewnej i paliwowej.', 'metanol-wagony'),
]
PRODUCT_IMG = {'zboza': 'zboza', 'pasza': 'pasza', 'nawozy': 'nawozy', 'biomasa-i-inne': 'biomasa', 'mocznik': 'mocznik', 'metanol': 'metanol'}

def img(name, w=1920):
    return f'{IMG}/{name}-{w}.jpg'

ARROW = lambda c='': icon('arrow-right', c)

# ---------------------------------------------------------------- header
def header(active):
    def cur(slug):
        return ' aria-current="page"' if slug == active else ''
    def li_cls(slugs):
        return ' current-menu-ancestor' if active in slugs else ''
    firma = ['firma', 'infrastruktura', 'historia', 'materialy-promocyjne']
    oferta = ['oferta'] + [s for s, *_ in PRZELADUNKI] + [s for s, *_ in TOWARY]
    sub_p = ''.join(f'\t\t<li class="menu-item menu-item-type-post_type menu-item-object-post"><a href="/{s}/"{cur(s)}>{t}</a></li>\n' for s, t, _ in PRZELADUNKI)
    sub_t = ''.join(f'\t\t<li class="menu-item menu-item-type-post_type menu-item-object-post"><a href="/{s}/"{cur(s)}>{t}</a></li>\n' for s, t, *_ in TOWARY)
    return f'''<header id="main-header" class="header site-header sticky z-50 font-body">
 <div class="topbar">
  <div class="site-container topbar__inner">
   <ul class="topbar__list">
    <li><a href="{MAPS}" target="_blank" rel="noopener">{icon('map-pin')}{ADDRESS}</a></li>
    <li><a href="tel:{PHONE.replace(' ', '')}">{icon('phone')}{PHONE}</a></li>
    <li class="topbar__hide-md"><a href="mailto:{EMAIL}">{icon('mail')}{EMAIL}</a></li>
   </ul>
   <div class="topbar__right">
    <ul class="topbar__list">
     <li><a href="https://silekol.pl/" target="_blank" rel="noopener">{icon('globe')}Grupa Silekol</a></li>
    </ul>
    <span class="topbar__divider" aria-hidden="true"></span>
    {social()}
   </div>
  </div>
 </div>
 <div class="site-container flex flex-wrap items-center justify-between py-3 md:min-h-[84px] md:flex-nowrap md:py-0">
 <a data-nav="logo" class="site-header__logo" href="/" aria-label="Silekol Terminal Nord – strona główna">
 <img width="116" height="52" src="/{THEME}/src/img/main-logo.svg" alt="Silekol Terminal Nord">
 </a>
  <button type="button" data-burger="wrap" aria-controls="primary-navigation" aria-expanded="false" aria-label="Menu główne" class="group size-11 items-center justify-center text-main">
 <span aria-hidden="true" class="relative block h-5 w-7">
 <span class="absolute inset-x-0 top-0 h-0.5 bg-current transition-transform group-aria-expanded:translate-y-[9px] group-aria-expanded:rotate-45"></span>
 <span class="absolute inset-x-0 top-[9px] h-0.5 bg-current group-aria-expanded:opacity-0"></span>
 <span class="absolute inset-x-0 top-[18px] h-0.5 bg-current transition-transform group-aria-expanded:-translate-y-[9px] group-aria-expanded:-rotate-45"></span>
 </span>
</button>
 <nav id="primary-navigation" data-nav="wrap" aria-label="Menu główne" class="w-full md:flex md:w-auto md:self-stretch">
 <div class="min-h-0 max-md:overflow-hidden md:flex">
 <ul id="menu-menu-1" class="header-menu"><li id="menu-item-228" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-has-children menu-item-228{li_cls(firma)}"><a href="/firma/">Firma</a>
<ul class="sub-menu">
	<li id="menu-item-197" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-197"><a href="/firma/"{cur('firma')}>O firmie</a></li>
	<li id="menu-item-193" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-193"><a href="/infrastruktura/"{cur('infrastruktura')}>Infrastruktura</a></li>
	<li id="menu-item-218" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-218"><a href="/historia/"{cur('historia')}>Historia</a></li>
	<li id="menu-item-219" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-219"><a href="/materialy-promocyjne/"{cur('materialy-promocyjne')}>Materiały promocyjne</a></li>
</ul>
</li>
<li id="menu-item-165" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-has-children menu-item-165{li_cls(oferta)}"><a href="/oferta/"{cur('oferta')}>Oferta</a>
<ul class="sub-menu">
	<li id="menu-item-226" class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-226"><a href="/oferta/#przeladunki">Przeładunki</a>
	<ul class="sub-menu">
{sub_p}	</ul>
</li>
	<li id="menu-item-227" class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-227"><a href="/oferta/#towary">Towary</a>
	<ul class="sub-menu">
{sub_t}	</ul>
</li>
</ul>
</li>
<li id="menu-item-dokumenty" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-dokumenty"><a href="/dokumenty-do-pobrania/"{cur('dokumenty-do-pobrania')}>Dokumenty</a></li>
<li id="menu-item-163" class="menu-item menu-item-type-post_type menu-item-object-page menu-item--cta menu-item-163"><a href="/kontakt/"{cur('kontakt')}>Kontakt</a></li>
</ul>
 <div class="nav-extra">
  <a href="mailto:{EMAIL}" class="inline-flex items-center gap-2">{icon('mail', 'size-4 text-accent')}{EMAIL}</a>
  <a href="tel:{PHONE.replace(' ', '')}" class="inline-flex items-center gap-2">{icon('phone', 'size-4 text-accent')}{PHONE}</a>
  {social()}
 </div>
 </div>
 </nav>
  </div>
</header>'''

# ---------------------------------------------------------------- footer
def footer(cta=True):
    band = ''
    if cta:
        band = f'''<section class="cta-band" aria-labelledby="cta-title">
 <div class="site-container cta-band__inner">
  <div>
   <p class="eyebrow eyebrow--light">Współpraca</p>
   <h2 id="cta-title" class="cta-band__title mt-3">Planujesz przeładunek lub składowanie towaru?</h2>
   <p class="cta-band__text">Opowiedz nam o ładunku, a przygotujemy rozwiązanie dopasowane do jego specyfiki i terminów.</p>
  </div>
  <div class="cta-band__actions">
   <a class="btn btn--white" href="/kontakt/">Skontaktuj się{ARROW()}</a>
   <a class="btn btn--ghost" href="mailto:{EMAIL}">{icon('mail')}Napisz e-mail</a>
  </div>
 </div>
</section>
'''
    p_links = ''.join(f'<li><a href="/{s}/">{t}</a></li>' for s, t, _ in PRZELADUNKI)
    t_links = ''.join(f'<li><a href="/{s}/">{t}</a></li>' for s, t, *_ in TOWARY)
    return f'''{band}<footer id="colophon" class="footer site-footer font-body">
 <div class="site-container site-footer__main">
  <div class="site-footer__brand">
   <a href="/" class="inline-block" aria-label="Silekol Terminal Nord – strona główna"><img width="176" height="80" src="/{THEME}/src/img/main-logo-white.svg" alt="Silekol Terminal Nord"></a>
   <p class="site-footer__about">Nowoczesny terminal przeładunkowo-magazynowy w północnej części Portu Szczecin. Część Grupy Silekol.</p>
   {social('social--lg')}
  </div>
  <nav aria-label="Firma">
   <h2 class="footer-title">Firma</h2>
   <ul class="footer-links">
    <li><a href="/firma/">O firmie</a></li>
    <li><a href="/infrastruktura/">Infrastruktura</a></li>
    <li><a href="/historia/">Historia</a></li>
    <li><a href="/materialy-promocyjne/">Materiały promocyjne</a></li>
    <li><a href="/dokumenty-do-pobrania/">Dokumenty do pobrania</a></li>
   </ul>
  </nav>
  <nav aria-label="Oferta">
   <h2 class="footer-title">Oferta</h2>
   <ul class="footer-links">{p_links}{t_links}</ul>
  </nav>
  <div>
   <h2 class="footer-title">Kontakt</h2>
   <address class="footer-contact">
    <a href="{MAPS}" target="_blank" rel="noopener">{icon('map-pin')}<span>Silekol Terminal Nord<br>{ADDRESS.replace(', ', '<br>')}</span></a>
    <a href="tel:{PHONE.replace(' ', '')}">{icon('phone')}<span>{PHONE}</span></a>
    <a href="mailto:{EMAIL}">{icon('mail')}<span class="break-all">{EMAIL}</span></a>
   </address>
  </div>
 </div>
 <div class="site-container site-footer__bottom">
  <p>© 2026 Silekol Terminal Nord. Wszelkie prawa zastrzeżone.</p>
  <ul>
   <li><a href="/polityka-prywatnosci/">Polityka prywatności</a></li>
   <li><a href="https://silekol.pl/" target="_blank" rel="noopener">silekol.pl</a></li>
  </ul>
 </div>
</footer>'''

# ---------------------------------------------------------------- elementy wspólne
def crumbs(items):
    lis = []
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li><span aria-current="page">{label}</span></li>')
        else:
            lis.append(f'<li><a href="{href}">{label}</a></li>')
    return f'<nav class="breadcrumbs" aria-label="Ścieżka nawigacji"><ol><li><a href="/">Strona główna</a></li>{"".join(lis)}</ol></nav>'

def page_hero(title, crumb_items, eyebrow=None, lead=None, bg=None, product=None, h='h1'):
    cls = 'page-hero'
    bg_html = ''
    if bg:
        cls += ' page-hero--image'
        bg_html = f'<img class="page-hero__bg" src="{bg}" alt="" fetchpriority="high">'
    if product:
        cls += ' page-hero--product'
    eb = f'<p class="eyebrow eyebrow--light">{eyebrow}</p>' if eyebrow else ''
    ld = f'<p class="page-hero__lead">{lead}</p>' if lead else ''
    media = ''
    if product:
        media = f'<div class="page-hero__media"><img src="{product[0]}" alt="{product[1]}" width="1152" height="864" fetchpriority="high"></div>'
    return f'''<section class="{cls}">
 {bg_html}
 <div class="site-container page-hero__inner">
  <div class="page-hero__text">
   {crumbs(crumb_items)}
   {eb}
   <{h} class="h-page">{title}</{h}>
   {ld}
  </div>
  {media}
 </div>
</section>'''

STATS = [
    ('1 mln+', 'ton rocznie, deklarowana zdolność przeładunkowa'),
    ('120 mln zł', 'wartość modernizacji zakończonej w 2026 r.'),
    ('28 000 m²', 'placów składowych na terenie terminala'),
    ('3 × 5 000 m³', 'zbiorniki na towary płynne'),
]
def stats(overlap=False):
    s = ''.join(f'<div class="stat"><span class="stat__value">{v}</span><span class="stat__label">{l}</span></div>' for v, l in STATS)
    return f'<div class="stats{" stats--overlap" if overlap else ""}">{s}</div>'

def offer_card(slug, title, text, image, wide=False):
    return f'''<a href="/{slug}/" class="offer-card{' offer-card--wide' if wide else ''}">
  <div class="offer-card__media"><img src="{image}" alt="" loading="lazy" width="960" height="720"></div>
  <div class="offer-card__body">
   <div class="offer-card__title"><h3 class="h-card">{title}</h3><span class="offer-card__arrow">{ARROW()}</span></div>
   <p class="offer-card__text">{text}</p>
  </div>
 </a>'''

# ---------------------------------------------------------------- strony
def home():
    chips_p = ''.join(f'<li><a class="chip" href="/{s}/">{t}</a></li>' for s, t, _ in PRZELADUNKI)
    chips_t = ''.join(f'<li><a class="chip" href="/{s}/">{t}</a></li>' for s, t, *_ in TOWARY)
    return 'homepage', f'''
<section class="hero">
 <picture>
  <source media="(max-width: 575px)" srcset="/wp-content/uploads/2026/11/silekol-design-terminal-panorama-576x620.jpg">
  <img class="hero__bg" src="/wp-content/uploads/2026/11/silekol-design-terminal-panorama.jpg" width="1440" height="620" alt="Panorama terminalu w Szczecinie" fetchpriority="high">
 </picture>
 <div class="site-container">
  <div class="hero__content">
   <p class="eyebrow eyebrow--light">Port Szczecin, nabrzeże SNOP</p>
   <h1 class="h-display">Logistic Solutions<br>for You.</h1>
   <p class="hero__lead">Silekol Terminal Nord to nowoczesny terminal przeładunkowo-magazynowy w północnej części Portu Szczecin. Obsługujemy ładunki masowe, płynne i zworkowane w relacjach morskich, kolejowych i drogowych.</p>
   <div class="hero__actions">
    <a class="btn btn--primary" href="/oferta/">Zobacz ofertę{ARROW()}</a>
    <a class="btn btn--ghost" href="/firma/">Poznaj terminal</a>
   </div>
  </div>
 </div>
</section>
<div class="site-container">{stats(overlap=True)}</div>

<section class="section" aria-labelledby="uslugi-title">
 <div class="site-container">
  <div class="section-head section-head--row">
   <div class="grid gap-3.5">
    <p class="eyebrow">Oferta</p>
    <h2 id="uslugi-title" class="h-section">Usługi w terminalu SNOP</h2>
   </div>
   <p class="lead">Przeładunki ładunków masowych i składowanie towarów płynnych. Każda usługa i każdy towar mają własną podstronę ze szczegółami.</p>
  </div>
  <div class="grid gap-6 lg:grid-cols-2">
   <article class="service-card">
    <a class="service-card__media" href="/oferta/#przeladunki" tabindex="-1" aria-hidden="true">
     <img src="{img('chwytak-uslugi', 960)}" alt="" loading="lazy" width="960" height="720">
     <span class="service-card__tag">Usługi</span>
    </a>
    <div class="service-card__body">
     <h3 class="h-card text-2xl"><a href="/oferta/#przeladunki">Przeładunki</a></h3>
     <p class="text-muted">Przeładunek i składowanie towarów sypkich w silosach, magazynach i halach, z obsługą statków, wagonów i aut.</p>
     <ul class="chip-list">{chips_p}</ul>
     <div class="service-card__footer"><a class="link-arrow" href="/oferta/#przeladunki">Wszystkie przeładunki{ARROW()}</a></div>
    </div>
   </article>
   <article class="service-card">
    <a class="service-card__media" href="/oferta/#towary" tabindex="-1" aria-hidden="true">
     <img src="{img('metanol-wagony', 960)}" alt="" loading="lazy" width="960" height="720">
     <span class="service-card__tag">Towary</span>
    </a>
    <div class="service-card__body">
     <h3 class="h-card text-2xl"><a href="/oferta/#towary">Towary</a></h3>
     <p class="text-muted">Mocznik i metanol, czyli surowce dla rolnictwa, przemysłu chemicznego, drzewnego i motoryzacyjnego.</p>
     <ul class="chip-list">{chips_t}</ul>
     <div class="service-card__footer"><a class="link-arrow" href="/oferta/#towary">Wszystkie towary{ARROW()}</a></div>
    </div>
   </article>
  </div>
 </div>
</section>

<section class="section section--mist" aria-labelledby="terminal-title">
 <div class="site-container grid gap-x-16 gap-y-6 lg:grid-cols-2">
  <p class="eyebrow max-lg:order-2 lg:col-start-2 lg:row-start-1">O terminalu</p>
  <div class="media-frame aspect-[4/3] self-start max-lg:order-1 max-lg:mb-4 lg:col-start-1 lg:row-start-2"><img src="{img('nabrzeze-dzwig', 960)}" alt="Dźwig przeładunkowy na nabrzeżu SNOP" loading="lazy" width="960" height="720"></div>
  <div class="grid content-start gap-6 max-lg:order-3 lg:col-start-2 lg:row-start-2">
   <h2 id="terminal-title" class="h-section">Nowoczesny partner logistyczny nad Odrą</h2>
   <p class="lead">Obiekt powstał w wyniku gruntownej modernizacji dawnego terminalu przy ul. Nad Odrą 72 i został otwarty w maju 2026 roku. Stawiamy na niezawodność, wysoką jakość usług i elastyczność operacyjną.</p>
   <ul class="feature-list">
    <li class="feature"><span class="feature__icon">{icon('ship')}</span><div><p class="feature__title">Transport morski</p><p class="feature__text">Nabrzeże SNOP, część północna i południowa, jednostki do 145 m.</p></div></li>
    <li class="feature"><span class="feature__icon">{icon('train-front')}</span><div><p class="feature__title">Kolej i drogi</p><p class="feature__text">Zmodernizowane bocznice kolejowe i obsługa transportu samochodowego.</p></div></li>
    <li class="feature"><span class="feature__icon">{icon('warehouse')}</span><div><p class="feature__title">Magazyny i zbiorniki</p><p class="feature__text">Hala na materiały sypkie, silos zbożowy i trzy zbiorniki na produkty płynne.</p></div></li>
   </ul>
   <div class="flex flex-wrap gap-3"><a class="btn btn--blue" href="/firma/">O firmie{ARROW()}</a><a class="btn btn--outline" href="/historia/">Historia terminala</a></div>
  </div>
 </div>
</section>'''

def firma():
    return 'flex', f'''
{page_hero('O firmie', [('Firma', '/firma/'), ('O firmie', '')], eyebrow='Silekol Terminal Nord', lead='Nowoczesny terminal morski w północnej części Portu Szczecin,<br class="max-md:hidden"> część Grupy Silekol.', bg=img('terminal-lotnicze'))}
<section class="section">
 <div class="site-container grid gap-10 lg:grid-cols-2 lg:gap-16">
  <div class="grid content-start gap-6">
   <p class="eyebrow">O nas</p>
   <h2 class="h-section">Nowoczesny terminal morski w Porcie Szczecin</h2>
   <p class="lead">Silekol Terminal Nord (STN) to nowoczesny terminal morski zlokalizowany w północnej części Portu Szczecin. Obiekt powstał w wyniku gruntownej modernizacji dawnego terminalu i został oficjalnie otwarty w maju 2026 roku po inwestycji wartej 120 milionów złotych. Terminal jest częścią Grupy Silekol.</p>
   <div class="wysiwyg"><p>Nowa infrastruktura obejmuje nowy magazyn materiałów sypkich, silosy zbożowe, trzy nowoczesne zbiorniki na produkty płynne oraz zmodernizowane bocznice kolejowe. Terminal może obsługiwać zboża, pasze, nawozy, minerały, biomasę, metanol i inne produkty przemysłowe. Jego deklarowana zdolność przeładunkowa przekracza milion ton rocznie.</p>
<p>Silekol Terminal Nord konsekwentnie buduje swoją pozycję nowoczesnego partnera logistycznego, stawiającego na niezawodność, wysoką jakość usług oraz operacyjną elastyczność.</p></div>
  </div>
  <div class="media-frame aspect-[4/3] lg:relative lg:aspect-auto lg:min-h-full"><img class="lg:absolute lg:inset-0 lg:object-bottom" src="{img('zbiorniki', 960)}" alt="Zbiorniki na towary płynne z logo Silekol Terminal Nord" loading="lazy" width="960" height="720"></div>
 </div>
 <div class="site-container mt-14 lg:mt-20">{stats()}</div>
</section>
<section class="section section--mist">
 <div class="site-container grid gap-6 md:grid-cols-2">
  <a href="/historia/" class="offer-card offer-card--wide">
   <div class="offer-card__media"><img src="{img('historia-elewator', 960)}" alt="" loading="lazy" width="960" height="720"></div>
   <div class="offer-card__body"><div class="offer-card__title"><h3 class="h-card">Historia terminala</h3><span class="offer-card__arrow">{ARROW()}</span></div><p class="offer-card__text">Od przedwojennego elewatora przy nabrzeżu Snop do nowoczesnego terminalu.</p></div>
  </a>
  <a href="/infrastruktura/" class="offer-card offer-card--wide">
   <div class="offer-card__media"><img src="{img('nabrzeze-dzwig', 960)}" alt="" loading="lazy" width="960" height="720"></div>
   <div class="offer-card__body"><div class="offer-card__title"><h3 class="h-card">Infrastruktura</h3><span class="offer-card__arrow">{ARROW()}</span></div><p class="offer-card__text">Nabrzeże, zaplecze magazynowo-składowe, urządzenia przeładunkowe i wydajność.</p></div>
  </a>
 </div>
</section>'''

def historia():
    def item(date, title, paras, image=None, caption=None):
        body = ''.join(f'<p>{p}</p>' for p in paras)
        if image:
            return f'''<li class="timeline__item">
 <p class="timeline__date">{date}</p>
 <h2 class="timeline__title">{title}</h2>
 <div class="timeline__body timeline__body--media">
  <div class="wysiwyg">{body}</div>
  <figure class="timeline__figure"><img src="{image}" alt="{caption}" loading="lazy" width="960" height="720"><figcaption>{caption}</figcaption></figure>
 </div>
</li>'''
        return f'''<li class="timeline__item">
 <p class="timeline__date">{date}</p>
 <h2 class="timeline__title">{title}</h2>
 <div class="timeline__body"><div class="wysiwyg">{body}</div></div>
</li>'''
    items = [
        item('Lata 20. XX w.', 'Początki portu i magazynów zbożowych', [
            'Historia terminala przy obecnej ulicy Nad Odrą 72 w Szczecinie sięga początków XX wieku, a jej ważnym etapem były lata 20. XX wieku. W tym okresie szczeciński port rozwijał infrastrukturę do przeładunku i magazynowania zbóż, odpowiadając na rosnące potrzeby handlu morskiego oraz konkurencję ze strony innych portów regionu.',
            'Na terenie dzisiejszego terminala istniał już wcześniej spichlerz, który początkowo nosił nazwę „Landrat von Flügge”, a następnie „Gotzlow”. W kolejnych latach funkcjonowały tam także inne obiekty magazynowe. Rozbudowa zaplecza zbożowego była związana z dążeniem do zwiększenia możliwości przeładunkowych portu oraz sprawniejszej obsługi dostaw transportem wodnym i kolejowym.',
            'W 1927 roku pojawiła się koncepcja budowy nowoczesnego, większego elewatora zbożowego. Planowana inwestycja miała zwiększyć pojemność magazynową i usprawnić przeładunek towarów masowych. Przedsięwzięcie wpisywało się w szerszy program rozwoju szczecińskiej infrastruktury portowej w okresie międzywojennym.']),
        item('1929–1935', 'Budowa przedwojennego elewatora', [
            'Budowę nowego elewatora rozpoczęto około 1929 roku. Inwestycja napotkała jednak trudności związane z wielkim kryzysem gospodarczym, dlatego realizacja projektu trwała dłużej niż pierwotnie zakładano.',
            'Obiekt powstawał przy nabrzeżu Snop, na terenie Stołczyna, w północnej części Szczecina. Ze względu na trudne, podmokłe podłoże konieczne było zastosowanie odpowiednich rozwiązań konstrukcyjnych. Elewator stanowił ważny element infrastruktury przeładunkowej, umożliwiającej magazynowanie zbóż i ich transport pomiędzy statkami a środkami transportu lądowego.',
            'Przedwojenny elewator stał się przez dziesięciolecia charakterystycznym elementem krajobrazu portowego. Jego konstrukcja i funkcja odzwierciedlały znaczenie, jakie w gospodarce Szczecina miały handel zbożem oraz obsługa towarów masowych.'],
            img('historia-elewator', 960), 'Silo Gotzlow, archiwalna fotografia elewatora'),
        item('1935', 'Zakończenie budowy i rozwój funkcji elewatora', [
            'W 1935 roku zakończono zasadnicze prace przy przedwojennym elewatorze na nabrzeżu Snop. Obiekt służył do magazynowania ziarna oraz obsługi ruchu towarowego w porcie. Jego istnienie potwierdza, że lokalizacja ta miała znaczenie dla szczecińskiego handlu zbożem.',
            'W kolejnych dziesięcioleciach elewator pozostawał istotnym elementem infrastruktury przeładunkowej tej części portu. Z biegiem czasu zmieniały się wyposażenie techniczne, organizacja pracy i sposób wykorzystania obiektu, jednak podstawowa funkcja związana z obsługą ładunków sypkich pozostawała ważnym elementem działalności tego terenu.']),
        item('1992', 'Powstanie spółki Andreas', [
            'W 1992 roku powstała spółka Andreas, która rozpoczęła działalność na terenie portu w Szczecinie. Firma specjalizowała się w usługach elewatorowych oraz przeładunku i magazynowaniu zbóż i pasz. Wykorzystywała nabrzeże Snop oraz istniejącą infrastrukturę portową, rozwijając działalność w oparciu o transport morski, kolejowy i samochodowy.',
            'W późniejszym okresie kompleks obejmował elewator o pojemności 6000 ton, cztery silosy o łącznej pojemności 16 000 ton oraz magazyn płaski mieszczący 6000 ton. Łączna pojemność magazynowa wynosiła zatem około 28 000 ton. Infrastruktura umożliwiała równoczesną obsługę różnych rodzajów transportu.'],
            img('historia-terminal', 960), 'Terminal przed modernizacją: elewator, silosy i magazyn płaski'),
        item('2024–2025', 'Przejęcie i przebudowa terminala', [
            'W 2024 roku terminal Andreas wszedł w nowy etap rozwoju. 22 października 2024 roku 100% udziałów spółki Andreas przejęła Szczecińska Baza Magazynowa, powiązana z Grupą Silekol. Nowy właściciel zapowiedział szeroko zakrojoną modernizację infrastruktury i zwiększenie możliwości przeładunkowych.',
            'W 2025 roku rozpoczęto rozbiórkę starego, przedwojennego elewatora oraz istniejących silosów. Był to symboliczny moment w historii obiektu: po około dziewięciu dekadach z krajobrazu tej części Szczecina znikała konstrukcja przypominająca o przedwojennych początkach portowej działalności zbożowej. Nie oznaczało to jednak zakończenia funkcjonowania terminala, lecz przygotowanie terenu pod nową infrastrukturę.']),
    ]
    final = f'''<li class="timeline__item timeline__item--final">
 <div class="timeline__card">
  <p class="timeline__date">18 maja 2026</p>
  <h2 class="timeline__title">Otwarcie Silekol Terminal Nord</h2>
  <div class="wysiwyg wysiwyg--light"><p>Po około 15 miesiącach modernizacji, 18 maja 2026 roku, oficjalnie otwarto Silekol Terminal Nord. Inwestycja o wartości około 120 mln zł przekształciła dawny terminal w nowoczesny obiekt przeładunkowo-magazynowy.</p>
<p>Nowa infrastruktura obejmuje nowy magazyn materiałów sypkich, silosy zbożowe, trzy nowoczesne zbiorniki na produkty płynne oraz zmodernizowane bocznice kolejowe. Terminal może obsługiwać zboża, pasze, nawozy, minerały, biomasę, metanol i inne produkty przemysłowe. Jego deklarowana zdolność przeładunkowa przekracza milion ton rocznie.</p></div>
  <figure class="timeline__card-media"><img src="{img('terminal-lotnicze', 960)}" alt="Silekol Terminal Nord po modernizacji" loading="lazy" width="960" height="540"></figure>
 </div>
</li>'''
    return 'flex', f'''
{page_hero('Historia terminala', [('Firma', '/firma/'), ('Historia', '')], eyebrow='Od 1929 roku nad Odrą', lead='Od przedwojennego elewatora przy nabrzeżu Snop do nowoczesnego terminalu przeładunkowo-magazynowego.', bg=img('historia-elewator'))}
<section class="section">
 <div class="site-container">
  <ol class="timeline">
{''.join(items)}
{final}
  </ol>
 </div>
</section>'''

def infrastruktura():
    snop = {'Snop N': [('DWT', '8 000*'), ('LOA', '131 m'), ('BOA', '20 m'), ('Zanurzenie (draft)', '6,9 m'), ('Długość jednostki', 'do 115 m**')],
            'Snop S': [('DWT', '8 000*'), ('LOA', '205 m'), ('BOA', '20 m'), ('Zanurzenie (draft)', '7,3 m'), ('Długość jednostki', 'do 145 m**')]}
    cards = ''.join(
        f'<div class="spec-card"><h3 class="spec-card__title">{icon("anchor")}Nabrzeże {k}</h3><dl class="spec-list">' +
        ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in v) + '</dl></div>' for k, v in snop.items())
    cap = [('25 000 mt', 'Hala magazynowo-operacyjna'), ('8 000 mt', 'Boxy magazynowe'), ('4 000 mt', 'Silos ziarnowy'), ('3 × 5 000 m³', 'Zbiorniki na towary płynne')]
    cap_html = ''.join(f'<div class="capacity"><span class="capacity__value">{v}</span><span class="capacity__label">{l}</span></div>' for v, l in cap)
    place = [('2 × 7 000 m²', 'Place składowe'), ('3 × 3 000 m²', 'Place składowe'), ('2 × 1 500 m²', 'Place składowe'), ('ok. 28 000 m²', 'Łącznie powierzchni składowej')]
    place_html = ''.join(f'<div class="capacity{" capacity--accent" if i == 3 else ""}"><span class="capacity__value">{v}</span><span class="capacity__label">{l}</span></div>' for i, (v, l) in enumerate(place))
    rates = [('Import luzem (nawozy)', '4 000–5 000 mt/d'), ('Import towarów płynnych', '600 m³/h'), ('Import luzem (inne towary)', '2 000–2 500 mt/d'),
             ('Eksport luzem', '2 000 mt/d'), ('Załadunek aut (luzem)', '100 mt/h'), ('Załadunek aut (płynne)', '80 m³/h'), ('Rozładunek aut', '100 mt/h'),
             ('Załadunek wagonów (luzem)', '150 mt/h'), ('Rozładunek wagonów (luzem)', '100 mt/h'), ('Załadunek wagonów (płynne)', '150 m³/h')]
    rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rates)
    return 'flex', f'''
{page_hero('Infrastruktura', [('Firma', '/firma/'), ('Infrastruktura', '')], eyebrow='Nabrzeże, magazyny, urządzenia', lead='Nabrzeże SNOP, zaplecze magazynowo-składowe oraz urządzenia przeładunkowe – parametry, pojemności i wydajność terminala.', bg=img('zbiorniki'))}
<section class="section">
 <div class="site-container grid gap-8 lg:grid-cols-2 lg:gap-16">
  <p class="lead">Silekol Terminal Nord w Szczecinie to nowoczesny obiekt przeładunkowo-magazynowy, który w wyniku przeprowadzonej modernizacji nabrzeża oraz zaplecza technicznego znacząco rozwinął swoje możliwości operacyjne. Dzięki inwestycjom w infrastrukturę portową, wyposażenie przeładunkowe i organizację procesów logistycznych terminal aspiruje do grona najbardziej nowoczesnych i sprawnych operacyjnie terminali w Porcie Szczecin.</p>
  <div class="wysiwyg"><p>Naszym priorytetem jest zapewnienie klientom wysokiego standardu obsługi, efektywnej realizacji operacji przeładunkowych oraz elastycznego podejścia do zróżnicowanych potrzeb logistycznych. Łączymy rozwinięte zaplecze magazynowo-składowe z dostępem do transportu morskiego, kolejowego i samochodowego, tworząc kompleksowe rozwiązania dla obsługi ładunków masowych, towarów płynnych oraz innych grup towarowych.</p></div>
 </div>
</section>
<section class="section page-hero !py-[clamp(3.5rem,7vw,6rem)]" id="nabrzeze">
 <div class="site-container grid gap-10 lg:gap-14">
 <div class="grid gap-10 lg:grid-cols-2 lg:items-center lg:gap-16">
  <div class="grid content-start gap-6">
   <p class="eyebrow eyebrow--light">Nabrzeże SNOP</p>
   <h2 class="h-section !text-white">Nabrzeże</h2>
   <div class="wysiwyg wysiwyg--light"><p>Istotnym elementem rozwoju Silekol Terminal Nord jest modernizacja infrastruktury nabrzeżowej oraz zaplecza sprzętowego. Zrealizowane prace pozwoliły podnieść standard techniczny obiektu i stworzyć warunki do sprawniejszej organizacji operacji portowych. Infrastruktura nabrzeża SNOP, obejmującego część północną i południową, stanowi podstawę obsługi transportu morskiego.</p></div>
  </div>
  <div class="media-frame aspect-[16/10]"><img src="{img('nabrzeze-dzwig', 960)}" alt="Nabrzeże SNOP z dźwigiem przeładunkowym" loading="lazy" width="960" height="720"></div>
 </div>
  <div>
   <div class="spec-grid">{cards}</div>
   <p class="footnotes">* Możliwość uzyskania zgody na większe jednostki.<br>** Możliwość uzyskania zgody na większe jednostki.</p>
  </div>
 </div>
</section>
<section class="section" id="zaplecze">
 <div class="site-container">
  <div class="section-head">
   <p class="eyebrow">Pojemność składowa</p>
   <h2 class="h-section">Zaplecze magazynowo-składowe</h2>
   <p class="lead">Zaplecze terminala obejmuje zróżnicowaną infrastrukturę magazynową i składową, umożliwiającą obsługę różnych rodzajów towarów.</p>
  </div>
  <h3 class="mb-4 text-sm font-bold uppercase tracking-[0.12em] text-muted">Towary luzem i płynne</h3>
  <div class="capacity-grid">{cap_html}</div>
  <h3 class="mt-10 mb-4 text-sm font-bold uppercase tracking-[0.12em] text-muted">Towar zworkowany i inne towary</h3>
  <div class="capacity-grid">{place_html}</div>
 </div>
</section>
<section class="section section--mist" id="wydajnosc">
 <div class="site-container grid gap-x-16 gap-y-6 lg:grid-cols-2 lg:items-start">
  <p class="eyebrow lg:col-start-1 lg:row-start-1">Urządzenia i wydajność</p>
  <div class="grid gap-6 lg:col-start-1 lg:row-start-2">
   <h2 class="h-section">Urządzenia przeładunkowe i wydajność</h2>
   <div class="wysiwyg"><p>Na wyposażeniu terminala są dźwigi elektryczne, ładowarki kołowe, wózki widłowe, a wśród sprzętów różne chwytaki do przeładunku materiałów sypkich o różnych pojemnościach czy towarów zworkowanych, zawiesia transportowe czy też węże do wyładunku towarów płynnych. Silekol Terminal Nord rozwija model pracy skoncentrowany na wydajności, terminowości i optymalnym wykorzystaniu infrastruktury.</p></div>
   <div class="media-frame aspect-[16/10]"><img src="{img('chwytak-uslugi', 960)}" alt="Chwytak do przeładunku materiałów sypkich" loading="lazy" width="960" height="720"></div>
  </div>
  <div class="table-card max-lg:mt-4 lg:col-start-2 lg:row-start-2">
   <table class="data-table">
    <caption>Raty operacyjne</caption>
    <tbody>{rows}</tbody>
   </table>
  </div>
 </div>
</section>'''

def materialy():
    v = lambda cap, vid: f'''<figure class="video-card">
   <div class="video-card__frame"><iframe title="{cap}" src="https://www.youtube.com/embed/{vid}?feature=oembed" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen loading="lazy"></iframe></div>
   <figcaption>{cap}</figcaption>
  </figure>'''
    return 'flex', f'''
{page_hero('Materiały promocyjne', [('Firma', '/firma/'), ('Materiały promocyjne', '')], eyebrow='Media', lead='Zapraszamy do zapoznania się z materiałami promocyjnymi prezentującymi Silekol Terminal Nord.')}
<section class="section">
 <div class="site-container grid gap-6 lg:grid-cols-2">
  {v('Film promocyjny z otwarcia Silekol Terminal Nord', 'l-KLoPVtl44')}
  {v('Silekol Terminal Nord w Kronice TVP', 'A4fMtQcRlaQ')}
 </div>
</section>
<section class="section section--mist" aria-labelledby="sport-title">
 <div class="site-container grid gap-10 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:items-center lg:gap-16">
  <div class="grid gap-6">
   <p class="eyebrow">Działania sponsoringowe</p>
   <h2 id="sport-title" class="h-section">Wspieramy sport i lokalną społeczność</h2>
   <div class="wysiwyg"><p>W Silekol Terminal Nord wierzymy, że silny biznes to nie tylko nowoczesna infrastruktura, sprawna logistyka i rozwój gospodarczy, lecz także aktywne uczestnictwo w życiu regionu. Angażujemy się w inicjatywy, które budują więzi społeczne, wspierają lokalne środowiska i tworzą przestrzeń do wspólnego działania. Jesteśmy dumni, że możemy wspierać sport w naszym regionie, angażując się w inicjatywy związane z klubami, które od lat budują lokalną tożsamość i gromadzą wokół siebie tysiące kibiców. Jesteśmy sponsorem klubów Pogoni Szczecin oraz Chemika Police.</p>
<p>Współpraca ze środowiskiem sportowym jest dla nas ważnym elementem odpowiedzialnego uczestnictwa w życiu Pomorza Zachodniego. Wierzymy, że sport ma moc łączenia ludzi, inspirowania kolejnych pokoleń i wzmacniania lokalnej dumy.</p></div>
  </div>
  <div class="sponsor-logos">
   <div class="sponsor-logo"><img src="/wp-content/uploads/2026/12/stn/pogon-szczecin.png" alt="Pogoń Szczecin" loading="lazy" width="282" height="460"></div>
   <div class="sponsor-logo sponsor-logo--wide"><img src="/wp-content/uploads/2026/12/stn/chemik-police.png" alt="Chemik Police" loading="lazy" width="520" height="374"></div>
  </div>
 </div>
</section>'''

def oferta():
    p_cards = ''.join(offer_card(s, t, d, img(PRODUCT_IMG[s], 960)) for s, t, d in PRZELADUNKI)
    t_cards = ''.join(offer_card(s, t, d, img(ph, 960), wide=True) for s, t, d, ph in TOWARY)
    return 'offer', f'''
<h1 class="sr-only">Oferta</h1>
{page_hero('Oferta', [('Oferta', '')], eyebrow='Usługi w terminalu SNOP', lead='Przeładunki towarów masowych oraz obsługa towarów płynnych w relacjach morskich, kolejowych i drogowych.', bg=img('chwytak-uslugi'), h='p')}
<section class="section" id="przeladunki" aria-labelledby="przeladunki-title">
 <div class="site-container">
  <div class="section-head section-head--row">
   <div class="grid gap-3.5"><p class="eyebrow">Usługi</p><h2 id="przeladunki-title" class="h-section">Przeładunki</h2></div>
   <p class="lead">Rozbudowana infrastruktura i zaplecze magazynowe pozwalają nam prowadzić równocześnie wiele operacji przeładunkowych.</p>
  </div>
  <div class="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">{p_cards}</div>
 </div>
</section>
<section class="section section--mist" id="towary" aria-labelledby="towary-title">
 <div class="site-container">
  <div class="section-head section-head--row">
   <div class="grid gap-3.5"><p class="eyebrow">Towary</p><h2 id="towary-title" class="h-section">Towary</h2></div>
   <p class="lead">Surowce, które obsługujemy w terminalu. Zapytaj o cenę, dostępność, specyfikację i warunki dostawy.</p>
  </div>
  <div class="grid gap-6 md:grid-cols-2">{t_cards}</div>
 </div>
</section>'''

def detail(slug):
    """Podstrona usługi (przeładunki) lub towaru – ten sam szablon, inne dane."""
    src = open(f'{SRC}/{slug}/index.html').read()
    body = re.search(r'<div class="wysiwyg[^"]*"[^>]*>(.*?)</div>\s*</div>\s*</article>', src, re.S).group(1).strip()
    summary = re.search(r'<div class="wysiwyg post-summary[^"]*">(.*?)</div>\s*</section>', src, re.S)
    paras = re.findall(r'<p>.*?</p>', body, re.S)
    lead = re.sub(r'</?p>', '', paras[0]).strip()
    rest = body.replace(paras[0], '', 1).strip()
    is_p = slug in [s for s, *_ in PRZELADUNKI]
    group = 'Przeładunki' if is_p else 'Towary'
    anchor = '/oferta/#przeladunki' if is_p else '/oferta/#towary'
    siblings = [(s, t) for s, t, *_ in (PRZELADUNKI if is_p else TOWARY)]
    title = dict(siblings)[slug]
    AC = ' aria-current="page"'
    nav = ''.join(f'<li><a href="/{s}/"{AC if s == slug else ""}>{t}{icon("chevron-right")}</a></li>' for s, t in siblings)
    other = 'Towary' if is_p else 'Przeładunki'
    other_href = '/oferta/#towary' if is_p else '/oferta/#przeladunki'
    callout = ''
    if summary:
        callout = f'<div class="callout mt-12">{summary.group(1).strip()}</div>'
    situ = ''
    if not is_p:
        ph = dict((s, p) for s, _, _, p in TOWARY)[slug]
        situ = f'<figure class="media-frame aspect-[16/9] mt-12"><img src="{img(ph, 1920)}" alt="{title} w Silekol Terminal Nord" loading="lazy" width="1920" height="1080"></figure>'
    return 'post', f'''
{page_hero(title, [('Oferta', '/oferta/'), (group, anchor), (title, '')], eyebrow=group, lead=lead, product=(img(PRODUCT_IMG[slug], 960), title))}
<section class="section">
 <div class="site-container detail-layout">
  <aside class="detail-layout__nav" aria-label="{group} – nawigacja">
   <nav class="side-nav" aria-label="{group}">
    <p class="side-nav__title">{group}</p>
    <ul>{nav}</ul>
    <a class="link-arrow mt-4 px-3.5 text-sm whitespace-nowrap" href="{other_href}">Zobacz też: {other}{ARROW()}</a>
   </nav>
  </aside>
  <article class="detail-layout__main min-w-0">
   <div class="wysiwyg post-details">{rest}</div>
   {situ}
   {callout}
  </article>
  <aside class="detail-layout__aside" aria-label="Zapytaj o ofertę">
   <div class="contact-card">
    <p class="contact-card__title">Zapytaj o ofertę</p>
    <p class="text-sm">Przygotujemy rozwiązanie dopasowane do rodzaju ładunku, wolumenu i terminów.</p>
    <a class="contact-card__mail" href="mailto:{EMAIL}">{icon('mail')}{EMAIL}</a>
    <a class="btn btn--primary mt-1" href="/kontakt/">Kontakt{ARROW()}</a>
   </div>
  </aside>
 </div>
</section>'''

def kontakt():
    src = open(f'{SRC}/kontakt/index.html').read()
    iframe_src = re.search(r'<iframe[^>]*src="([^"]+)"', src).group(1)
    return 'contact', f'''
{page_hero('Kontakt', [('Kontakt', '')], eyebrow='Silekol Terminal Nord', lead='Zapraszamy do kontaktu w sprawie przeładunków, składowania i towarów. Terminal znajduje się w północnej części Portu Szczecin, przy nabrzeżu SNOP.')}
<section class="section">
 <div class="site-container contact-grid">
  <div class="contact-panel">
   <div class="grid gap-2"><p class="eyebrow">Dane kontaktowe</p><h2 class="h-card text-2xl">Silekol Terminal Nord</h2></div>
   <address class="footer-contact">
    <div>{icon('map-pin')}<span><strong>Adres</strong>{ADDRESS}</span></div>
    <div>{icon('phone')}<span><strong>Telefon</strong><a href="tel:{PHONE.replace(' ', '')}">{PHONE}</a></span></div>
    <div>{icon('mail')}<span><strong>E-mail</strong><a class="break-all" href="mailto:{EMAIL}">{EMAIL}</a></span></div>
   </address>
   <div class="flex flex-wrap gap-3">
    <a class="btn btn--blue" href="mailto:{EMAIL}">Napisz do nas{ARROW()}</a>
    <a class="btn btn--outline" href="{MAPS}" target="_blank" rel="noopener">{icon('map-pin')}Wyznacz trasę</a>
   </div>
   <div class="border-t border-line pt-5"><p class="mb-3 text-sm text-muted">Obserwuj nas</p><div class="text-navy">{social()}</div></div>
  </div>
  <div class="map-frame"><iframe src="{iframe_src}" title="Mapa dojazdu do Silekol Terminal Nord" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
 </div>
</section>'''

def dokumenty():
    # lista i kolejność od klienta (23.12.2026); None = brak pliku. Regulamin ma usunięty prywatny e-mail doradcy (str. 32)
    docs = [('Terminal Information Booklet', 'terminal-information-booklet', '1,4 MB'),
            ('Certyfikat GMP+', 'certyfikat-gmp', '0,3 MB'),
            ('Certyfikat GMP+ GMO', 'certyfikat-gmp-gmo', '0,3 MB'),
            ('Certyfikat ISO 9001', 'certyfikat-iso-9001', '0,3 MB'),
            ('Ogólne Zasady Przeładunku i Składowania (OWS)', 'ogolne-zasady-przeladunku-i-skladowania', '0,4 MB'),
            ('Regulamin Pracy Bocznicy', 'regulamin-pracy-bocznicy', '0,9 MB'),
            ('Taryfa Opłat Portowych', 'taryfa-oplat-portowych', '0,3 MB'),
            ('Informacja dla społeczeństwa', 'informacja-dla-spoleczenstwa', '0,4 MB')]
    def item(t, f, size):
        if not f:
            return f'''<li><div class="doc-item">
     <span class="doc-item__icon">{icon('file-text')}</span>
     <span>{t}<span class="doc-item__meta">Dokument w przygotowaniu</span></span>
    </div></li>'''
        return f'''<li><a class="doc-item" href="/wp-content/uploads/2026/12/dokumenty/{f}.pdf" target="_blank" rel="noopener">
     <span class="doc-item__icon">{icon('file-text')}</span>
     <span>{t}<span class="doc-item__meta">PDF, {size}</span></span>
     <span class="doc-item__dl" aria-hidden="true">{icon('download')}</span>
    </a></li>'''
    items = ''.join(item(*d) for d in docs)
    return 'flex', f'''
{page_hero('Dokumenty do pobrania', [('Dokumenty do pobrania', '')], eyebrow='Dla klientów i kontrahentów', lead='Certyfikaty, regulaminy, taryfa opłat i informacje o terminalu.')}
<section class="section">
 <div class="site-container grid gap-10 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:gap-16 lg:items-start">
  <ul class="doc-list">{items}</ul>
  <div class="media-frame aspect-[4/5] max-lg:hidden"><img class="object-[53%_50%]" src="{img('terminal-dron')}" alt="Silekol Terminal Nord z lotu ptaka" loading="lazy" width="1920" height="1080"></div>
 </div>
</section>'''

def polityka():
    src = open(f'{SRC}/polityka-prywatnosci/index.html').read()
    art = re.search(r'(<article class="text.*?</article>)', src, re.S).group(1)
    art = art.replace('class="text my-8 pb-10"', 'class="text"')
    return 'text', f'''
{page_hero('Polityka prywatności', [('Polityka prywatności', '')])}
<section class="section">
 <div class="site-container max-w-[52rem]">{art}</div>
</section>'''

PAGES = {
    '': ('', home, None),
    'firma': ('O firmie', firma, 'firma'),
    'historia': ('Historia', historia, 'historia'),
    'infrastruktura': ('Infrastruktura', infrastruktura, 'infrastruktura'),
    'materialy-promocyjne': ('Materiały promocyjne', materialy, 'materialy-promocyjne'),
    'oferta': ('Oferta', oferta, 'oferta'),
    'kontakt': ('Kontakt', kontakt, 'kontakt'),
    'dokumenty-do-pobrania': ('Dokumenty do pobrania', dokumenty, 'dokumenty-do-pobrania'),
    'polityka-prywatnosci': ('Polityka prywatności', polityka, None),
}
for s, t, *_ in PRZELADUNKI + [(a, b, c) for a, b, c, _ in TOWARY]:
    PAGES[s] = (t, (lambda s=s: detail(s)), s)

# ---------------------------------------------------------------- składanie
# tylko prototyp: Barba wyłączona dla wszystkich linków (statyczne ścieżki względne psują się po podmianie kontenera; na file:// brak pushState)
PREVIEW_JS = ('<script>document.addEventListener("DOMContentLoaded",function(){'
              'document.querySelectorAll("a[href]").forEach(function(a){a.setAttribute("data-barba-prevent","")})});</script>')

# typografia: jednoliterowe spójniki i przyimki (a, i, o, u, w, z) nie zostają na końcu wiersza
SKIP = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', re.S)
ORPHAN = re.compile(r'(?<![\w&;])([aiouwzAIOUWZ]) (?=\S)')

def typo(doc):
    head, sep, body = doc.partition('<body')
    parts = SKIP.split(body)
    for i in range(0, len(parts), 2):
        parts[i] = ORPHAN.sub(lambda m: m.group(1) + '&nbsp;', parts[i])
    return head + sep + ''.join(parts)

def relativize(doc, depth):
    pre = '../' * depth
    def fix(path):
        path = path or '/'
        if path.startswith('/'):
            path = path[1:]
        frag = ''
        if '#' in path:
            path, frag = path.split('#', 1)
            frag = '#' + frag
        if path == '' or path.endswith('/'):
            path += 'index.html'
        return pre + path + frag
    # linki z kotwicą (#) bez Barby – przeglądarka sama przewinie do sekcji
    doc = re.sub(r'<a ([^>]*?)href="(/[^"#]*#[^"]+)"', r'<a \1data-barba-prevent href="\2"', doc)
    doc = re.sub(r'http://silekol\.local(/[^"\'\s)>,]*)?', lambda m: fix(m.group(1)), doc)
    doc = re.sub(r'(href|src)="(/[^/"][^"]*|/)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', doc)
    doc = re.sub(r'(srcset)="([^"]+)"', lambda m: 'srcset="' + re.sub(r'(^|,\s*)(/[^\s,]+)', lambda n: n.group(1) + fix(n.group(2)), m.group(2)) + '"', doc)
    return doc

def build_page(slug):
    title, fn, active = PAGES[slug]
    path = f'{SRC}/{slug}/index.html' if slug else f'{SRC}/index.html'
    src = open(path).read()
    head = re.search(r'<head>(.*?)</head>', src, re.S).group(1)
    head = re.sub(r'<script type="module" crossorigin src="http://localhost:5173/@vite/client"></script>', '', head)
    head = re.sub(r'<script type="module" crossorigin src="http://localhost:5173/src/scripts/main.ts"></script>',
                  f'<link rel="stylesheet" href="/{CSS}">\n' + PREVIEW_JS + f'\n<script defer src="/{JS}"></script>', head)
    page_title = f'{title} | Silekol Terminal Nord' if title else 'Silekol Terminal Nord | Terminal przeładunkowy w Porcie Szczecin'
    head = re.sub(r'<title>.*?</title>', f'<title>{page_title}</title>', head)
    head = head.replace('<meta name="theme-color" content="#ffffff">', '<meta name="theme-color" content="#0a2540">')
    head = head.replace('<meta name="robots" content="max-image-preview:large">', '<meta name="robots" content="noindex, nofollow">')
    tail = src[src.index('<script>\n var ajaxurl'):] if '<script>\n var ajaxurl' in src else src[src.index('</footer>') + 9:]
    tail = tail.replace(' </div>\n\n', '', 1) if tail.startswith(' </div>') else tail
    ns, content = fn()
    doc = f'''<!DOCTYPE html>
<html lang="pl-PL">
<head>{head}</head>
<body data-barba="wrapper">
 <div id="page" class="site">
 {header(active)}
 <div id="content" class="site-content">
  <div class="main-info font-body" data-barba="container" data-barba-namespace="{ns}">
{content}
  </div>
 </div>
 {footer(cta=slug not in ('kontakt',))}
 </div>
 {tail}'''
    depth = 1 if slug else 0
    out = f'{OUT}/{slug}/index.html' if slug else f'{OUT}/index.html'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(relativize(typo(doc), depth))

if __name__ == '__main__':
    for slug in PAGES:
        build_page(slug)
    print('ok', len(PAGES), 'stron')
