# Gitar araç sayfası — inceleme için taslak

**Adres:** `/en/remove-guitar-from-song` · **Dal:** `gitar-arac-sayfasi` (commit `da3da51`)
**Durum: YAYINLANMADI.** Sen "yayınla" demeden siteye çıkmaz.

Yerelde bakmak istersen: `npx --yes wrangler dev` ya da önizleme sunucusu —
`http://localhost:3456/en/remove-guitar-from-song.html`

---

## Ne yapıldı

| | |
|---|---|
| Sayfa | `en/remove-guitar-from-song.html` — ürün sayfası, blog yazısı değil |
| Dil | Yalnız İngilizce. **hreflang yok** (çeviri sürümü yok). Nav'daki dil seçici i18n.js tarafından 6 dilli *ana sayfa* açılırına çevriliyor — hep geçerli adresler |
| Film | `assets/video/r8-remove-guitar-en.mp4` — 25 MB → **9,0 MB** (1280×720, iki geçişli x264, AAC 96k, faststart) |
| Poster | `assets/video/r8-remove-guitar-en.jpg` — filmin **18. saniyesi** ("Hear that riff on its own.", String Instrument satırı seçili, imleç S'in üstünde). `preload="none"` — sayfa açılırken video inmiyor |
| Şema | WebPage + BreadcrumbList + **VideoObject** + **FAQPage** (JSON-LD, geçerli) |
| Sitemap | `tools/build-sitemap.py` içine `TOOLS` bölümü eklendi; sitemap 162 → **163 URL** |
| Araç zinciri | inject-theme → inject-marka → inject-analytics → build-sitemap çalıştırıldı; marka/tema/analytics zaten uyumlu geldi |

### Çapraz bağlantılar
- `/en/blog/how-to-remove-an-instrument-from-a-song` → yeni sayfa (Guitarist bölümünde)
- yeni sayfa → o rehber ("The longer version of that idea…")
- `/en/blog/how-to-find-the-guitar-chords-of-a-song` → yeni sayfa (VoxoMix adımları listesinde)
- `/en/blog/how-to-tune-a-guitar` → yeni sayfa (yarım ses aşağı akort bölümünde)

Rehberden tek satır bile kopyalanmadı; o rehber "nasıl yapılır", bu sayfa ürün sayfası.

---

## Doğruluk — brifteki tuzakların hepsi tutuyor

- **"Guitar" diye kanal yok.** Sayfa her yerde **String Instrument** diyor, ve bunu açıkça
  söylüyor: *"There is no channel called Guitar."*
- **Free'de gitar ayrı değil.** Hem plan tablosunda (ilk satır: Free `—`), hem renkli
  kutuda, hem de SSS'de yazıyor: Free 4 kanala ayırır, gitar klavyeyle birlikte
  **Other Instruments**'a karışır, ayrı gitar kanalı **Basic**'te başlar.
  Sayfada hiçbir yerde "bedava gitarı sil" denmiyor.
- **"No signup" yazılmadı.**
- **Çevrimdışı** derken her seferinde "ilk giriş ve lisans kontrolü internete bağlı"
  cümlesi yanında — hem Dürüst sınırlar'da hem SSS'de.
- **7 günlük deneme** için kart gerektiği ve 7. günde ücretliye döndüğü yazıyor.
- **Kayıt / gitar akor diyagramı / akort cihazı → Student+**, **MP3 → Basic+**,
  **WAV + toplu dışa aktarma → Producer**.
- Rakip ya da başka şirket adı geçmiyor. Yavaşlatma öne çıkarılmadı (hiç geçmiyor).
- **"M'ye bas" yerine "M düğmesine tıkla"** yazdım: uygulamada M ve S klavye kısayolu
  değil, kanal satırındaki düğmeler (`electron/src/index.html:7031`).

---

## Ölçümler

375 / 430 / 768 / 1440 piksel × aydınlık + karanlık, hepsi gerçek tarayıcıda render edildi:

- **Yatay taşma: 0** (her genişlikte).
- **Video oranı tam 16:9** her genişlikte.
- **En düşük metin kontrastı 4,80:1** (aydınlık temada tablodaki yeşil ✓) — AA sınırı 4,5.
  Gövde metni 6,75:1 (aydınlık) / 7,87:1 (karanlık).
- **Telefonda plan tablosu 375 px'te tam sığıyor** — yatay kaydırma yok. Satır başlığı
  yapışkan (daha dar ekranda kayarsa kaybolmasın diye).
- Konsol temiz, 404 yok, SSS akordeonu çalışıyor, film sesi %50'den başlıyor.

---

## Senin kararını bekleyen 3 şey

**1. Ana sayfada "no signup required" yazıyor.**
Brif "No signup yazma" diyor ve ana sayfaya dokunmamamı istiyor — ama ana sayfadaki
indirme kartında `Start for free — no signup required.` ve `Free • No signup required`
yazıyor, **aynı sayfanın SSS'si ise girişin gerektiğini söylüyor**. Yeni sayfada bu ifadeyi
kullanmadım. Ana sayfadaki iki satırı da düzelteyim mi? (6 dilde `i18n.js` sözlüğünde,
`download.sub` ve `download.version`.)

**2. İndirmeleri bu sayfadan ayırt etme.**
Şu an `download_click` olayı `os`, `page_language`, `placement` taşıyor. `placement`
hem ana sayfada hem burada `download_card` döndüğü için **açık parametrelerle ayrılmıyor**.
Ama gtag her olaya `page_location`'ı kendisi ekliyor, yani GA4'te
*Keşif → olay adı `download_click` + boyut "Sayfa konumu"* ile **bugün de ayrılabiliyor**.
Daha sağlamı: `analytics.js`'e açık bir `page_path` parametresi eklemek. Bunun bedeli
`inject-analytics.py` sürümünü 4 → 5 yapıp ~139 sayfayı yeniden damgalamak. İstersen yaparım.

**3. Tabloya "Record yourself over the song" satırını koydum.**
Doğru (uygulamada Student+), ama **sitenin plan kartlarında kayıt hiç yazmıyor** —
yalnız uygulamanın kendi plan tablosunda var. Kalsın mı, yoksa site neyi söylüyorsa
onunla mı sınırlı kalayım?

---

## 6 hafta sonra bakılacak iki sayı

1. **Search Console** → bu URL'nin gösterim sayısı ve ortalama sırası
   (`remove guitar from song`, `guitar backing track` sorguları).
2. **GA4** → `download_click` olayının bu sayfadan gelen sayısı
   (3. maddedeki ayrımı kurarsak doğrudan, kurmazsak Sayfa konumu boyutuyla).

Ozan'ın Trends verisi "remove guitar from song"un ABD'de zayıf (en çok 4), "backing
track"in güçlü (78) olduğunu söylüyordu; o yüzden "backing track" hem başlıkta hem
gövdede geçiyor. İlk ölçümde asıl bakılacak sorgu bu.

---

## Sayfanın tam metni

```
TITLE: Remove Guitar From a Song & Make a Backing Track | VoxoMix
DESCRIPTION: Mute the guitar in any song and keep the rest of the band. VoxoMix splits the song into channels on your own computer, so the backing track is ready in minutes. Mac and Windows.

# Remove the guitar from a song and play it yourself
VoxoMix splits a song into separate channels on your own computer. Mute the guitar and the rest of the band keeps playing — your backing track is ready in a couple of minutes.
macOS (Apple Silicon)
M1, M2, M3, M4, M5 • .dmg
Windows
Windows 10/11 • .exe
Free to install and try. A separate guitar channel starts on the Basic plan — on the Free plan the guitar is mixed in with the keyboards. The table below shows exactly what each plan gives you.

60 seconds: a song goes in, the String Instrument channel goes quiet, and a new guitar part is recorded over what is left.

## HOW IT WORKS
## Three steps, about two minutes

### Drop the song in
MP3, WAV, FLAC, AAC or M4A. Separation runs on your own computer — the file is never uploaded to a server.
### Mute “String Instrument”
There is no channel called Guitar. The guitar is in the row named String Instrument. Click the M button on that row and it drops out, while drums, bass, keys and vocals keep playing.
### Play it yourself
What is left is a backing track with a guitar-shaped hole in it. Pick up your guitar and fill it — at full tempo, in the original key.

## THE OTHER DIRECTION
## Or listen to the guitar on its own

Same row, the button next door. Press S on String Instrument and everything else goes quiet — you hear only the guitar. That is how you learn the riff: solo it until you have the part, then mute it and play it yourself against the band.
M and S work on every channel, so you can take out the bass, the drums or the vocals the same way. The longer version of that idea is in our guide on removing an instrument from a song.

## PLANS
## What you need, and where it starts

FREE
BASIC
STUDENT
PRODUCER
Separate “String Instrument” channel
—
✓
✓
✓
Channels a song is split into
4
6
6+
6+
Songs per month
2
10
50
Unlimited
Longest song
4 min
5 min
7 min
No limit
Export the backing track as MP3
—
✓
✓
✓
Lossless WAV export
—
—
—
✓
Guitar chord diagrams
—
—
✓
✓
Record yourself over the song
—
—
✓
✓
Instrument tuner
—
—
✓
✓
About the Free plan, plainly: it splits a song into 4 channels, and the guitar is not one of them. It is mixed into Other Instruments together with the keyboards, so muting that row takes the keys out with it. Free is the right way to see whether separation sounds good on your own songs — but to mute the guitar by itself you need Basic or higher.
You can also try everything on the Producer plan free for 7 days. It asks for a card and becomes a paid Producer subscription on day 7 unless you cancel before then.
Full plan details and prices are on the pricing page.

## HONEST LIMITS
## What separation does not do

Separation is good enough to practise against, and it is not magic. It is better to know where it struggles before you judge the result.
- Some trace can remain. When instruments share the same frequency range, small amounts of bleed and artefacts survive the split. On a sparse arrangement you will barely notice; on a dense, heavily compressed production you sometimes still hear a ghost of the guitar.
- Layered and heavily distorted guitars are harder. A single clean part separates more cleanly than six tracks of saturated rhythm guitar panned across the stereo field.
- The channel is “String Instrument”, not “your guitar”. It carries the string instruments of the song as a group, so muting it can take more than the one part you had in mind.
- The internet is needed once. The separation itself runs on your computer and your song never leaves it — but the first sign-in and the licence check do need a connection. After that the app works offline.

## FAQ
## Questions people ask first

**S: Which channel is the guitar in?**
There is no channel called Guitar. The guitar lives in the row named String Instrument, and that is the one you mute with M. On the Free plan this channel is not separated on its own — the guitar sits inside Other Instruments together with the keyboards.
**S: Can I remove the guitar on the free plan?**
Not on its own. The Free plan splits a song into 4 channels and the guitar is not one of them, so muting the row it is in takes the keyboards out too. You can install the app and try the whole workflow for free, but muting the guitar by itself needs the Basic plan or higher. The 7-day Producer trial also covers it — it asks for a card and converts on day 7 unless you cancel.
**S: Can I export the backing track and take it with me?**
Yes. MP3 export is available from the Basic plan upward, so you can carry the guitarless mix to your phone or to rehearsal. Producer adds lossless WAV and a batch export that saves every channel at once.
**S: Does the guitar disappear completely?**
Usually it drops far enough that you can play over it without fighting the record — but not always perfectly. Dense, heavily compressed productions and layered distorted guitars are the hard cases, and a trace can survive. Try it on your own songs before you decide.
**S: Does it work offline?**
The separation runs entirely on your own computer and your music files never leave it. An internet connection is needed once, for the first sign-in and the licence check. After that you can work offline.

## GET STARTED
## Put your guitar back in the song

Install VoxoMix, drop in a song you have been trying to learn, and mute the String Instrument channel. If it does not sound good on your own music, you have lost nothing but a download.
macOS (Apple Silicon)
M1, M2, M3, M4, M5 • .dmg
Windows
Windows 10/11 • .exe

```
