#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# /es/ /fr/ /de/ blog/index.html sayfalarını en/blog/index.html tabanından üretir.
# Kart başlık+açıklamalarını çevrilmiş yazı dosyalarından okur; nav/footer/chrome
# metnini per-lang sözlükten baker. Kullanım: python3 tools/build-blog-index.py es fr de
import re, html, os, sys

WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = sys.argv[1:] or ['es', 'fr', 'de']
ALL = ['tr', 'en', 'es', 'fr', 'de', 'it']
LOCALE = {'es': 'es_ES', 'fr': 'fr_FR', 'de': 'de_DE', 'it': 'it_IT'}

# Kart sırası = EN index sırası. (topic, slug-per-lang, category-key, read, date-per-lang)
POSTS = [
    {'key': 'sarkinin_melodisini_kula', 'read': 8,
     'slug': {'es': 'como-sacar-la-melodia-de-una-cancion', 'fr': 'trouver-la-melodie-dune-chanson-a-loreille', 'de': 'melodie-eines-songs-heraushoeren', 'it': 'capire-la-melodia-di-una-canzone-a-orecchio'},
     'date': {'es': '22 de diciembre de 2026', 'fr': '22 décembre 2026', 'de': '22. Dezember 2026', 'it': '22 dicembre 2026'}},
    {'key': 'gitar_akort_etme', 'read': 8,
     'slug': {'es': 'como-afinar-la-guitarra', 'fr': 'accorder-sa-guitare', 'de': 'gitarre-stimmen', 'it': 'come-accordare-la-chitarra'},
     'date': {'es': '9 de diciembre de 2026', 'fr': '9 décembre 2026', 'de': '9. Dezember 2026', 'it': '9 dicembre 2026'}},
    {'key': 'sarkinin_akorlarini_tran', 'read': 7,
     'slug': {'es': 'como-transportar-los-acordes-de-una-cancion', 'fr': 'transposer-les-accords-dune-chanson', 'de': 'akkorde-eines-songs-transponieren', 'it': 'trasportare-gli-accordi-di-una-canzone'},
     'date': {'es': '3 de diciembre de 2026', 'fr': '3 décembre 2026', 'de': '3. Dezember 2026', 'it': '3 dicembre 2026'}},
    {'key': 'sarkinin_uzerine_ses_kay', 'read': 6,
     'slug': {'es': 'como-grabar-tu-voz-sobre-una-cancion', 'fr': 'senregistrer-sur-une-chanson', 'de': 'eigene-stimme-ueber-einen-song-aufnehmen', 'it': 'registrare-la-voce-su-una-canzone'},
     'date': {'es': '26 de noviembre de 2026', 'fr': '26 novembre 2026', 'de': '26. November 2026', 'it': '26 novembre 2026'}},
    {'key': 'sarkinin_gitar_akorlarin', 'read': 7,
     'slug': {'es': 'como-sacar-los-acordes-de-guitarra-de-una-cancion', 'fr': 'trouver-les-accords-guitare-dune-chanson', 'de': 'gitarrenakkorde-eines-songs-herausfinden', 'it': 'trovare-gli-accordi-per-chitarra-di-una-canzone'},
     'date': {'es': '23 de noviembre de 2026', 'fr': '23 novembre 2026', 'de': '23. November 2026', 'it': '23 novembre 2026'}},
    {'key': 'kanal_ayirma_programi_na', 'read': 8,
     'slug': {'es': 'como-elegir-un-programa-para-separar-pistas', 'fr': 'choisir-un-logiciel-de-separation-de-pistes', 'de': 'stem-splitter-software-auswaehlen', 'it': 'scegliere-un-programma-per-separare-le-tracce'},
     'date': {'es': '23 de noviembre de 2026', 'fr': '23 novembre 2026', 'de': '23. November 2026', 'it': '23 novembre 2026'}},
    {'key': 'sarkinin_sozlerini_cikar', 'read': 7,
     'slug': {'es': 'como-sacar-la-letra-de-una-cancion', 'fr': 'transcrire-les-paroles-dune-chanson', 'de': 'songtext-eines-songs-transkribieren', 'it': 'trascrivere-il-testo-di-una-canzone'},
     'date': {'es': '7 de noviembre de 2026', 'fr': '7 novembre 2026', 'de': '7. November 2026', 'it': '7 novembre 2026'}},
    {'key': 'sarkinin_bir_bolumunu_do', 'read': 7,
     'slug': {'es': 'como-repetir-una-parte-de-una-cancion-en-bucle', 'fr': 'boucler-un-passage-dune-chanson', 'de': 'songabschnitt-in-der-schleife-ueben', 'it': 'ripetere-una-parte-di-una-canzone-in-loop'},
     'date': {'es': '2 de noviembre de 2026', 'fr': '2 novembre 2026', 'de': '2. November 2026', 'it': '2 novembre 2026'}},
    {'key': 'sarkidan_bas_ayirma', 'read': 7,
     'slug': {'es': 'como-sacar-el-bajo-de-una-cancion', 'fr': 'isoler-la-basse-dune-chanson', 'de': 'bass-aus-einem-song-isolieren', 'it': 'isolare-il-basso-di-una-canzone'},
     'date': {'es': '2 de noviembre de 2026', 'fr': '2 novembre 2026', 'de': '2. November 2026', 'it': '2 novembre 2026'}},
    {'key': 'sarkinin_piyano_akorlari', 'read': 7,
     'slug': {'es': 'como-sacar-los-acordes-de-piano-de-una-cancion', 'fr': 'trouver-les-accords-piano-dune-chanson', 'de': 'klavierakkorde-eines-songs-herausfinden', 'it': 'trovare-gli-accordi-per-pianoforte-di-una-canzone'},
     'date': {'es': '19 de octubre de 2026', 'fr': '19 octobre 2026', 'de': '19. Oktober 2026', 'it': '19 ottobre 2026'}},
    {'key': 'bpm', 'read': 8,
     'slug': {'es': 'como-saber-el-bpm-de-una-cancion', 'fr': 'trouver-le-bpm-dune-chanson', 'de': 'bpm-eines-songs-herausfinden', 'it': 'trovare-i-bpm-di-una-canzone'},
     'date': {'es': '14 de octubre de 2026', 'fr': '14 octobre 2026', 'de': '14. Oktober 2026', 'it': '14 ottobre 2026'}},
    {'key': 'karaoke', 'read': 8,
     'slug': {'es': 'como-hacer-un-karaoke-de-cualquier-cancion', 'fr': 'faire-une-version-karaoke-dune-chanson', 'de': 'karaoke-version-eines-songs-erstellen', 'it': 'fare-una-base-karaoke-da-una-canzone'},
     'date': {'es': '14 de octubre de 2026', 'fr': '14 octobre 2026', 'de': '14. Oktober 2026', 'it': '14 ottobre 2026'}},
    {'key': 'key',     'read': 8,
     'slug': {'es': 'como-cambiar-el-tono-de-una-cancion', 'fr': 'changer-la-tonalite-dune-chanson', 'de': 'tonart-eines-songs-aendern', 'it': 'cambiare-la-tonalita-di-una-canzone'},
     'date': {'es': '16 de septiembre de 2026', 'fr': '16 septembre 2026', 'de': '16. September 2026', 'it': '16 settembre 2026'}},
    {'key': 'vocals',  'read': 8,
     'slug': {'es': 'como-quitar-la-voz-de-una-cancion', 'fr': 'supprimer-la-voix-dune-chanson', 'de': 'gesang-aus-einem-song-entfernen', 'it': 'rimuovere-la-voce-da-una-canzone'},
     'date': {'es': '7 de septiembre de 2026', 'fr': '7 septembre 2026', 'de': '7. September 2026', 'it': '7 settembre 2026'}},
    {'key': 'chords',  'read': 9,
     'slug': {'es': 'como-encontrar-los-acordes-de-una-cancion', 'fr': 'trouver-les-accords-dune-chanson', 'de': 'akkorde-eines-songs-herausfinden', 'it': 'trovare-gli-accordi-di-una-canzone'},
     'date': {'es': '6 de septiembre de 2026', 'fr': '6 septembre 2026', 'de': '6. September 2026', 'it': '6 settembre 2026'}},
    {'key': 'instrument', 'read': 8,
     'slug': {'es': 'como-quitar-un-instrumento-de-una-cancion', 'fr': 'supprimer-un-instrument-dune-chanson', 'de': 'instrument-aus-einem-song-entfernen', 'it': 'rimuovere-uno-strumento-da-una-canzone'},
     'date': {'es': '6 de septiembre de 2026', 'fr': '6 septembre 2026', 'de': '6. September 2026', 'it': '6 settembre 2026'}},
    {'key': 'pillar',  'read': 12,
     'slug': {'es': 'como-practicar-con-cualquier-cancion', 'fr': 'travailler-nimporte-quelle-chanson-guide', 'de': 'mit-jedem-song-zu-hause-ueben', 'it': 'esercitarsi-con-qualsiasi-canzone-guida'},
     'date': {'es': '3 de agosto de 2026', 'fr': '3 août 2026', 'de': '3. August 2026', 'it': '3 agosto 2026'}},
    {'key': 'slow',    'read': 6,
     'slug': {'es': 'ralentizar-cancion-sin-cambiar-el-tono', 'fr': 'ralentir-une-chanson-sans-changer-la-hauteur', 'de': 'song-verlangsamen-ohne-tonhoehe', 'it': 'rallentare-una-canzone-senza-cambiare-tono'},
     'date': {'es': '27 de julio de 2026', 'fr': '27 juillet 2026', 'de': '27. Juli 2026', 'it': '27 luglio 2026'}},
    {'key': 'offline', 'read': 6,
     'slug': {'es': 'separacion-de-pistas-sin-conexion', 'fr': 'separation-de-pistes-hors-ligne', 'de': 'offline-stem-trennung', 'it': 'separazione-tracce-offline'},
     'date': {'es': '20 de julio de 2026', 'fr': '20 juillet 2026', 'de': '20. Juli 2026', 'it': '20 luglio 2026'}},
    {'key': 'howto',   'read': 8,
     'slug': {'es': 'como-usar-voxomix', 'fr': 'comment-utiliser-voxomix', 'de': 'voxomix-verwenden', 'it': 'come-usare-voxomix'},
     'date': {'es': '13 de julio de 2026', 'fr': '13 juillet 2026', 'de': '13. Juli 2026', 'it': '13 luglio 2026'}},
]

# category-key -> per-lang label
CAT = {
    'sarkinin_melodisini_kula': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'gitar_akort_etme': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'sarkinin_akorlarini_tran': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'sarkinin_uzerine_ses_kay': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'sarkinin_gitar_akorlarin': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'kanal_ayirma_programi_na': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'sarkinin_sozlerini_cikar': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'sarkinin_bir_bolumunu_do': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'sarkidan_bas_ayirma': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'sarkinin_piyano_akorlari': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'bpm':     {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'karaoke': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'key':     {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'vocals':  {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'chords':  {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'instrument': {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'pillar':  {'es': 'Guía completa', 'fr': 'Guide complet', 'de': 'Kompletter Guide', 'it': 'Guida completa'},
    'slow':    {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
    'offline': {'es': 'Comparativa', 'fr': 'Comparatif', 'de': 'Vergleich', 'it': 'Confronto'},
    'howto':   {'es': 'Guía', 'fr': 'Guide', 'de': 'Guide', 'it': 'Guida'},
}

CHROME = {
    'es': {
        'title': 'Blog de VoxoMix — Guías y consejos',
        'desc': 'El blog de VoxoMix: guías, consejos y tutoriales sobre separación de pistas, detección de acordes, análisis de BPM y producción musical con IA para Mac y Windows.',
        'ogd': 'Guías y consejos sobre separación de pistas, detección de acordes y producción musical con IA para Mac y Windows.',
        'schema_desc': 'Guías y consejos sobre separación de pistas, detección de acordes, análisis de BPM y producción musical con IA para Mac y Windows.',
        'h1': 'Blog de VoxoMix', 'sub': 'Guías sobre separación de pistas, detección de acordes y producción musical con IA para Mac y Windows',
        'read_more': 'Leer más →', 'min': 'min de lectura', 'home': 'Inicio', 'blog': 'Blog',
    },
    'fr': {
        'title': 'Blog VoxoMix — Guides et conseils',
        'desc': "Le blog VoxoMix : guides et conseils sur la séparation de pistes, la détection d'accords, l'analyse du BPM et la production musicale par IA pour Mac et Windows.",
        'ogd': "Guides et conseils sur la séparation de pistes, la détection d'accords et la production musicale par IA pour Mac et Windows.",
        'schema_desc': "Guides et conseils sur la séparation de pistes, la détection d'accords, l'analyse du BPM et la production musicale par IA pour Mac et Windows.",
        'h1': 'Blog VoxoMix', 'sub': "Guides sur la séparation de pistes, la détection d'accords et la production musicale par IA pour Mac et Windows",
        'read_more': 'Lire la suite →', 'min': 'min de lecture', 'home': 'Accueil', 'blog': 'Blog',
    },
    'de': {
        'title': 'VoxoMix Blog — Guides & Tipps',
        'desc': 'Der VoxoMix-Blog: Guides, Tipps und Tutorials zu Stem-Trennung, Akkorderkennung, BPM-Analyse und KI-Musikproduktion für Mac und Windows.',
        'ogd': 'Guides und Tipps zu Stem-Trennung, Akkorderkennung und KI-Musikproduktion für Mac und Windows.',
        'schema_desc': 'Guides und Tipps zu Stem-Trennung, Akkorderkennung, BPM-Analyse und KI-Musikproduktion für Mac und Windows.',
        'h1': 'VoxoMix Blog', 'sub': 'Guides zu Stem-Trennung, Akkorderkennung und KI-Musikproduktion für Mac und Windows',
        'read_more': 'Weiterlesen →', 'min': 'Min. Lesezeit', 'home': 'Start', 'blog': 'Blog',
    },
    'it': {
        'title': 'Blog di VoxoMix — Guide e consigli',
        'desc': 'Il blog di VoxoMix: guide e consigli su separazione delle tracce, riconoscimento degli accordi, analisi del BPM e produzione musicale con IA per Mac e Windows.',
        'ogd': 'Guide e consigli su separazione delle tracce, riconoscimento degli accordi e produzione musicale con IA per Mac e Windows.',
        'schema_desc': 'Guide e consigli su separazione delle tracce, riconoscimento degli accordi, analisi del BPM e produzione musicale con IA per Mac e Windows.',
        'h1': 'Blog di VoxoMix', 'sub': 'Guide su separazione delle tracce, riconoscimento degli accordi e produzione musicale con IA per Mac e Windows',
        'read_more': 'Leggi tutto →', 'min': 'min di lettura', 'home': 'Home', 'blog': 'Blog',
    },
}

# ---- i18n.js sözlüğü (nav/footer data-i18n bake) ----
def load_dict(lang):
    lines = open(f"{WEB}/assets/i18n.js", encoding="utf-8").read().split("\n")
    start = next(i for i, l in enumerate(lines) if re.match(rf'\s*{lang}:\s*\{{', l))
    d = {}
    val_re = re.compile(r"^\s*'([a-zA-Z0-9_.]+)'\s*:\s*'((?:\\.|[^'\\])*)'\s*,?\s*$")
    depth = 0
    for l in lines[start:]:
        depth += l.count("{") - l.count("}")
        m = val_re.match(l)
        if m:
            d[m.group(1)] = (m.group(2).replace("\\'", "'").replace('\\"', '"').replace("\\\\", "\\"))
        if depth <= 0 and "}" in l and val_re.match(l) is None and l.strip().startswith("}"):
            break
    return d

def esc_attr(s): return s.replace('&', '&amp;').replace('"', '&quot;')
def esc_txt(s):  return html.escape(s, quote=False)

def post_meta(lang, slug):
    p = open(f"{WEB}/{lang}/blog/{slug}.html", encoding="utf-8").read()
    t = re.search(r'<title>(.*?)</title>', p, re.S).group(1)
    t = re.sub(r'\s*[—-]\s*VoxoMix Blog\s*$', '', t).strip()
    d = re.search(r'<meta name="description" content="(.*?)"', p, re.S).group(1)
    return t, d

def hreflang_block():
    def href(l): return 'https://voxomix.com/' + ('' if l == 'tr' else l + '/') + 'blog/'
    rows = [f'  <link rel="alternate" hreflang="{l}" href="{href(l)}">' for l in ALL]
    rows.append(f'  <link rel="alternate" hreflang="x-default" href="{href("tr")}">')
    return "\n".join(rows)

def bake_body(page, d):
    def rt(m):
        return (m.group(1) + esc_txt(d[m.group(3)]) + m.group(5)) if m.group(3) in d else m.group(0)
    page, _ = re.subn(r'(<([a-zA-Z0-9]+)\b[^>]*\bdata-i18n="([^"]+)"[^>]*>)([^<]*)(</\2>)', rt, page)
    return page

def build(lang):
    c = CHROME[lang]; d = load_dict(lang)
    p = open(f"{WEB}/en/blog/index.html", encoding="utf-8").read()
    LEGAL = ['kullanim-sartlari', 'gizlilik', 'mesafeli-satis', 'teslimat-iade']
    p = p.replace('/en/', f'/{lang}/')
    for s in LEGAL: p = p.replace(f'/{lang}/{s}', f'/en/{s}')
    p = re.sub(r'<html lang="en">', f'<html lang="{lang}">', p, count=1)
    p = re.sub(r'<title>.*?</title>', f'<title>{esc_attr(c["title"])}</title>', p, count=1, flags=re.S)
    p = re.sub(r'(<meta name="description" content=")[^"]*(">)', lambda x: x.group(1)+esc_attr(c['desc'])+x.group(2), p, count=1)
    p = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', lambda x: x.group(1)+esc_attr(c['title'])+x.group(2), p, count=1)
    p = re.sub(r'(<meta name="twitter:title" content=")[^"]*(">)', lambda x: x.group(1)+esc_attr(c['title'])+x.group(2), p, count=1)
    p = re.sub(r'(<meta property="og:description" content=")[^"]*(">)', lambda x: x.group(1)+esc_attr(c['ogd'])+x.group(2), p, count=1)
    p = re.sub(r'(<meta property="og:locale" content=")[^"]*(">)', lambda x: x.group(1)+LOCALE[lang]+x.group(2), p, count=1)
    # hreflang
    p = re.sub(r'(?:\s*<link rel="alternate" hreflang="[^"]+" href="[^"]+">)+', "\n"+hreflang_block(), p, count=1)
    # JSON-LD Blog + Breadcrumb
    p = p.replace('"description": "Guides and tips on stem separation, chord detection, BPM analysis and AI music production for Mac and Windows.",',
                  f'"description": "{esc_attr(c["schema_desc"])}",')
    p = p.replace('"inLanguage": "en"', f'"inLanguage": "{lang}"')
    p = p.replace('"name": "Home", "item": "https://voxomix.com/'+lang+'/"',
                  f'"name": "{c["home"]}", "item": "https://voxomix.com/{lang}/"')
    # page-header
    p = re.sub(r'(<div class="page-header">\s*<h1>).*?(</h1>\s*<p>).*?(</p>)',
               lambda m: m.group(1)+esc_txt(c['h1'])+m.group(2)+esc_txt(c['sub'])+m.group(3), p, count=1, flags=re.S)
    # cards
    def card(post):
        t, desc = post_meta(lang, post['slug'][lang])
        return (
            f'    <a class="blog-card" href="/{lang}/blog/{post["slug"][lang]}">\n'
            f'      <span class="cat">{esc_txt(CAT[post["key"]][lang])}</span>\n'
            f'      <h2>{esc_txt(t)}</h2>\n'
            f'      <p>{esc_txt(desc)}</p>\n'
            f'      <div class="meta">{esc_txt(post["date"][lang])} · ~{post["read"]} {esc_txt(c["min"])} · <span class="read">{esc_txt(c["read_more"])}</span></div>\n'
            f'    </a>'
        )
    cards = "\n".join(card(pp) for pp in POSTS)
    p = re.sub(r'<div class="blog-list">.*?</div>\s*(?=</div>\s*<footer)',
               '<div class="blog-list">\n' + cards + '\n  </div>\n', p, count=1, flags=re.S)
    # bake nav/footer data-i18n
    p = bake_body(p, d)
    os.makedirs(f"{WEB}/{lang}/blog", exist_ok=True)
    open(f"{WEB}/{lang}/blog/index.html", "w", encoding="utf-8").write(p)
    print(f"✓ {lang}/blog/index.html")

for lang in LANGS:
    build(lang)
print("bitti.")
