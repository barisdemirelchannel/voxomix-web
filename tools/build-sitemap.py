#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# sitemap.xml'i tüm dillerle (tr/en/es/fr/de/it) yeniden üretir.
import os
WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://voxomix.com'
TODAY = '2026-12-22'

# post-key -> {lang: slug}
POSTS = {
  'sarkinin_melodisini_kula': {'tr':'sarkinin-melodisini-kulaktan-cikarma', 'en':'how-to-figure-out-the-melody-of-a-song-by-ear', 'es':'como-sacar-la-melodia-de-una-cancion', 'fr':'trouver-la-melodie-dune-chanson-a-loreille', 'de':'melodie-eines-songs-heraushoeren', 'it':'capire-la-melodia-di-una-canzone-a-orecchio'},
  'gitar_akort_etme': {'tr':'gitar-akort-etme', 'en':'how-to-tune-a-guitar', 'es':'como-afinar-la-guitarra', 'fr':'accorder-sa-guitare', 'de':'gitarre-stimmen', 'it':'come-accordare-la-chitarra'},
  'sarkinin_akorlarini_tran': {'tr':'sarkinin-akorlarini-transpoze-etme', 'en':'how-to-transpose-the-chords-of-a-song', 'es':'como-transportar-los-acordes-de-una-cancion', 'fr':'transposer-les-accords-dune-chanson', 'de':'akkorde-eines-songs-transponieren', 'it':'trasportare-gli-accordi-di-una-canzone'},
  'sarkinin_uzerine_ses_kay': {'tr':'sarkinin-uzerine-ses-kaydetme', 'en':'how-to-record-your-voice-over-a-song', 'es':'como-grabar-tu-voz-sobre-una-cancion', 'fr':'senregistrer-sur-une-chanson', 'de':'eigene-stimme-ueber-einen-song-aufnehmen', 'it':'registrare-la-voce-su-una-canzone'},
  'sarkinin_gitar_akorlarin': {'tr':'sarkinin-gitar-akorlarini-bulma', 'en':'how-to-find-the-guitar-chords-of-a-song', 'es':'como-sacar-los-acordes-de-guitarra-de-una-cancion', 'fr':'trouver-les-accords-guitare-dune-chanson', 'de':'gitarrenakkorde-eines-songs-herausfinden', 'it':'trovare-gli-accordi-per-chitarra-di-una-canzone'},
  'kanal_ayirma_programi_na': {'tr':'kanal-ayirma-programi-nasil-secilir', 'en':'how-to-choose-a-stem-splitter', 'es':'como-elegir-un-programa-para-separar-pistas', 'fr':'choisir-un-logiciel-de-separation-de-pistes', 'de':'stem-splitter-software-auswaehlen', 'it':'scegliere-un-programma-per-separare-le-tracce'},
  'sarkinin_sozlerini_cikar': {'tr':'sarkinin-sozlerini-cikarma', 'en':'how-to-transcribe-the-lyrics-of-a-song', 'es':'como-sacar-la-letra-de-una-cancion', 'fr':'transcrire-les-paroles-dune-chanson', 'de':'songtext-eines-songs-transkribieren', 'it':'trascrivere-il-testo-di-una-canzone'},
  'sarkinin_bir_bolumunu_do': {'tr':'sarkinin-bir-bolumunu-donguye-alma', 'en':'how-to-loop-a-section-of-a-song', 'es':'como-repetir-una-parte-de-una-cancion-en-bucle', 'fr':'boucler-un-passage-dune-chanson', 'de':'songabschnitt-in-der-schleife-ueben', 'it':'ripetere-una-parte-di-una-canzone-in-loop'},
  'sarkidan_bas_ayirma': {'tr':'sarkidan-bas-ayirma', 'en':'how-to-isolate-the-bass-from-a-song', 'es':'como-sacar-el-bajo-de-una-cancion', 'fr':'isoler-la-basse-dune-chanson', 'de':'bass-aus-einem-song-isolieren', 'it':'isolare-il-basso-di-una-canzone'},
  'sarkinin_piyano_akorlari': {'tr':'sarkinin-piyano-akorlarini-bulma', 'en':'how-to-find-the-piano-chords-of-a-song', 'es':'como-sacar-los-acordes-de-piano-de-una-cancion', 'fr':'trouver-les-accords-piano-dune-chanson', 'de':'klavierakkorde-eines-songs-herausfinden', 'it':'trovare-gli-accordi-per-pianoforte-di-una-canzone'},
  'bpm': {'tr':'sarkinin-bpmini-bulma', 'en':'how-to-find-the-bpm-of-a-song', 'es':'como-saber-el-bpm-de-una-cancion', 'fr':'trouver-le-bpm-dune-chanson', 'de':'bpm-eines-songs-herausfinden', 'it':'trovare-i-bpm-di-una-canzone'},
  'karaoke': {'tr':'sarkiyi-karaoke-yapma', 'en':'how-to-make-a-karaoke-version-of-any-song', 'es':'como-hacer-un-karaoke-de-cualquier-cancion', 'fr':'faire-une-version-karaoke-dune-chanson', 'de':'karaoke-version-eines-songs-erstellen', 'it':'fare-una-base-karaoke-da-una-canzone'},
  'key':     {'tr':'sarkinin-tonunu-degistirme','en':'how-to-change-the-key-of-a-song','es':'como-cambiar-el-tono-de-una-cancion','fr':'changer-la-tonalite-dune-chanson','de':'tonart-eines-songs-aendern','it':'cambiare-la-tonalita-di-una-canzone'},
  'vocals':  {'tr':'sarkidan-vokal-ayirma','en':'how-to-remove-vocals-from-a-song','es':'como-quitar-la-voz-de-una-cancion','fr':'supprimer-la-voix-dune-chanson','de':'gesang-aus-einem-song-entfernen','it':'rimuovere-la-voce-da-una-canzone'},
  'chords':  {'tr':'sarkinin-akorlarini-bulma','en':'how-to-find-the-chords-of-a-song','es':'como-encontrar-los-acordes-de-una-cancion','fr':'trouver-les-accords-dune-chanson','de':'akkorde-eines-songs-herausfinden','it':'trovare-gli-accordi-di-una-canzone'},
  'instrument': {'tr':'sarkidan-enstruman-ayirma','en':'how-to-remove-an-instrument-from-a-song','es':'como-quitar-un-instrumento-de-una-cancion','fr':'supprimer-un-instrument-dune-chanson','de':'instrument-aus-einem-song-entfernen','it':'rimuovere-uno-strumento-da-una-canzone'},
  'pillar':  {'tr':'sarkiyla-pratik-yapma-rehberi','en':'practice-any-song-complete-guide','es':'como-practicar-con-cualquier-cancion','fr':'travailler-nimporte-quelle-chanson-guide','de':'mit-jedem-song-zu-hause-ueben','it':'esercitarsi-con-qualsiasi-canzone-guida'},
  'slow':    {'tr':'sarki-hizini-dusurme-ses-bozulmadan','en':'slow-down-song-without-changing-pitch','es':'ralentizar-cancion-sin-cambiar-el-tono','fr':'ralentir-une-chanson-sans-changer-la-hauteur','de':'song-verlangsamen-ohne-tonhoehe','it':'rallentare-una-canzone-senza-cambiare-tono'},
  'offline': {'tr':'cevrimdisi-stem-ayirma','en':'offline-stem-separation','es':'separacion-de-pistas-sin-conexion','fr':'separation-de-pistes-hors-ligne','de':'offline-stem-trennung','it':'separazione-tracce-offline'},
  'howto':   {'tr':'voxomix-nasil-kullanilir','en':'how-to-use-voxomix','es':'como-usar-voxomix','fr':'comment-utiliser-voxomix','de':'voxomix-verwenden','it':'come-usare-voxomix'},
}
POST_MOD = {'sarkinin_melodisini_kula':'2026-12-22','gitar_akort_etme':'2026-12-09','sarkinin_akorlarini_tran':'2026-12-03','sarkinin_uzerine_ses_kay':'2026-11-26','sarkinin_gitar_akorlarin':'2026-11-23','kanal_ayirma_programi_na':'2026-11-23','sarkinin_sozlerini_cikar':'2026-11-07','sarkinin_bir_bolumunu_do':'2026-11-02','sarkidan_bas_ayirma':'2026-11-02','sarkinin_piyano_akorlari':'2026-10-19','bpm':'2026-10-20','karaoke':'2026-10-14','key':'2026-09-16','vocals':'2026-09-07','chords':'2026-09-06','instrument':'2026-09-06','pillar':'2026-07-17','slow':'2026-07-17','offline':'2026-07-17','howto':'2026-09-07'}
POST_PRIO = {'sarkinin_melodisini_kula':'0.8','gitar_akort_etme':'0.8','sarkinin_akorlarini_tran':'0.8','sarkinin_uzerine_ses_kay':'0.8','sarkinin_gitar_akorlarin':'0.8','kanal_ayirma_programi_na':'0.8','sarkinin_sozlerini_cikar':'0.8','sarkinin_bir_bolumunu_do':'0.8','sarkidan_bas_ayirma':'0.8','sarkinin_piyano_akorlari':'0.8','bpm':'0.8','karaoke':'0.8','key':'0.8','vocals':'0.8','chords':'0.8','instrument':'0.8','pillar':'0.9','slow':'0.8','offline':'0.8','howto':'0.8'}

def base(lang): return B + ('' if lang=='tr' else '/'+lang)

rows = []
def U(loc, mod, freq, prio):
    rows.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{mod}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>")

# Homepages
for lang in ['tr','en','es','fr','de','it']:
    mod = '2026-07-05' if lang in ('tr','en') else TODAY
    prio = '1.0' if lang=='tr' else '0.9'
    U(base(lang)+'/', mod, 'weekly', prio)
# About
for lang in ['tr','en','es','fr','de','it']:
    mod = '2026-07-05' if lang in ('tr','en') else TODAY
    U(base(lang)+'/hakkimizda', mod, 'monthly', '0.6')
# Blog indexes
for lang in ['tr','en','es','fr','de','it']:
    mod = '2026-09-06'
    U(base(lang)+'/blog/', mod, 'weekly', '0.7')
# Blog posts
for key, langs in POSTS.items():
    for lang in ['tr','en','es','fr','de','it']:
        mod = POST_MOD[key] if (lang in ('tr','en') or key in ('sarkinin_melodisini_kula','gitar_akort_etme','sarkinin_akorlarini_tran','sarkinin_uzerine_ses_kay','sarkinin_gitar_akorlarin','kanal_ayirma_programi_na','sarkinin_sozlerini_cikar','sarkinin_bir_bolumunu_do','sarkidan_bas_ayirma','sarkinin_piyano_akorlari','bpm','karaoke','key','vocals','chords','instrument','howto')) else TODAY
        U(f"{base(lang)}/blog/{langs[lang]}", mod, 'monthly', POST_PRIO[key])
# Araç sayfaları — ürün sayfaları, blog değil. ŞİMDİLİK YALNIZ İNGİLİZCE:
# başka dil sürümü yok, o yüzden hreflang da verilmiyor (22.12.2026).
# Karşılığı açılan dil olursa buraya diller eklenir.
TOOLS = {
  'remove-guitar-from-song': {'langs': ['en'], 'mod': '2026-12-22', 'prio': '0.8'},
}
for slug, meta in TOOLS.items():
    for lang in meta['langs']:
        U(f"{base(lang)}/{slug}", meta['mod'], 'monthly', meta['prio'])

# Legal — 10.11.2026'dan beri 6 dilde (tools/build-legal-lang.py üretiyor)
for slug in ['kullanim-sartlari','gizlilik','mesafeli-satis','teslimat-iade']:
    for lang in ['tr','en','es','fr','de','it']:
        U(f"{base(lang)}/{slug}", '2026-11-10', 'yearly', '0.3')

out = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n"
open(f"{WEB}/sitemap.xml","w",encoding="utf-8").write(out)
print(f"✓ sitemap.xml: {len(rows)} URL")
