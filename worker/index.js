/* voxomix.com — Worker
 * ---------------------------------------------------------------------------
 * Tek işi var: /download/mac ve /download/win sabit yollarını GitHub'daki
 * SON sürümün doğru dosyasına 302 ile yönlendirmek. Diğer her istek statik
 * dosyalara (ASSETS) düşer — site davranışı değişmez.
 *
 * NEDEN VAR:
 *   1) İndirme linki artık sürüme bağlı değil. Bugüne kadar 5 index.html'de
 *      elle güncelleniyordu ve iki kez üst üste tutmadı (önce v1.2.2'de,
 *      sonra v1.3.1'de kaldı) → ziyaretçi eski sürümü indirdi, üstüne bir de
 *      auto-update çekti. Sıra bağımlılığı da kalkıyor: dosya release'e
 *      yüklenmeden link "güncel" görünemez, çünkü sabit link diye bir şey yok.
 *   2) İndirme sayısı sunucu tarafında sayılabiliyor (count()). Reklam
 *      engelleyici bunu gizleyemez; GA4'teki download_click ise yalnızca
 *      çerez onayı vermiş ziyaretçileri görür.
 *
 * ⚠️ NEDEN GitHub API DEĞİL: api.github.com kimliksiz istekte saatte 60 ile
 * sınırlı ve limit IP başına. Worker'lar paylaşımlı IP'lerden çıktığı için bu
 * yol üretimde sürekli 403 yer (yerel testte de anında yedi). Onun yerine
 * electron-updater'ın zaten her sürüme yüklediği feed dosyaları okunuyor:
 * bunlar api.github.com değil github.com üzerinden, oran sınırı olmadan
 * ve `releases/latest/download/` sayesinde sürümden bağımsız erişilebiliyor.
 */

const REPO = 'barisdemirelchannel/voxomix-releases';
const LATEST = `https://github.com/${REPO}/releases/latest/download`;
// Feed okunamazsa insan gözüyle bakılabilecek release sayfası — ziyaretçi asla
// boş ekranla kalmasın. (Kırık indirme, yanlış sürümden beterdir.)
const FALLBACK = `https://github.com/${REPO}/releases/latest`;
const CACHE_TTL = 600; // sn

// os -> [feed dosyası, aranan uzantı]
const TARGETS = {
  mac: { feed: 'latest-mac.yml', ext: '.dmg' }, // feed'in `path`'i zip'tir (auto-update dosyası);
  win: { feed: 'latest.yml', ext: '.exe' },     // insanın indireceği dosyayı `files` listesinden seçiyoruz
};
const ALIASES = { macos: 'mac', osx: 'mac', windows: 'win', exe: 'win', dmg: 'mac' };

/* electron-updater feed'inden sürüm + dosya adlarını çıkar.
 * Tam YAML ayrıştırıcı gereksiz: dosyanın şeması sabit ve iki satır deseni yetiyor. */
function parseFeed(text) {
  const version = (text.match(/^version:\s*(.+)$/m) || [])[1];
  const files = [...text.matchAll(/^\s*-\s*url:\s*(.+)$/gm)].map((m) => m[1].trim());
  return { version: version ? version.trim() : null, files };
}

async function resolveAsset(os) {
  const target = TARGETS[os];
  const res = await fetch(`${LATEST}/${target.feed}`, {
    headers: { 'User-Agent': 'voxomix-web-worker' },
    // github.com kendi cache başlıklarını gönderiyor; kenar önbelleğini biz belirleyelim.
    cf: { cacheTtl: CACHE_TTL, cacheEverything: true },
  });
  if (!res.ok) return null;

  const { version, files } = parseFeed(await res.text());
  const name = files.find((f) => f.toLowerCase().endsWith(target.ext));
  if (!name) return null;

  // Sürüm etiketi kurmuyoruz: `releases/latest/download/<ad>` zaten son sürüme çözülüyor.
  return { url: `${LATEST}/${encodeURIComponent(name)}`, version, name };
}

/* İndirme sayacı — OLAY BAŞINA AYRI ANAHTAR.
 *
 * ⚠️ İlk sürüm tek anahtarı oku-artır-yaz yapıyordu ve ÖLÇÜLDÜ: 6 isteğin
 * yalnız 4'ü sayıldı. Sebep yalnızca eşzamanlılık değil — KV okuması ~60 sn'ye
 * kadar bayat olabiliyor, dolayısıyla arka arkaya gelen istekler aynı eski
 * değeri okuyup birbirinin üzerine yazıyor. Yani sayaç, tam da kampanya
 * yoğunluğunda sistematik olarak eksik sayardı.
 *
 * Çözüm: hiç okuma yapma, her indirme için benzersiz anahtar yaz. Sayım =
 * ön ekle listeleme (tools/download-stats.py). Kesin sonuç, yarış yok.
 * KV bağlı değilse sessizce atlanır → Worker KV olmadan da çalışır.
 * Sınır: ücretsiz planda 1.000 KV yazma/gün. Aşılırsa sayım düşer, indirme
 * etkilenmez; o hacme gelinirse Workers Analytics Engine'e geçilmeli. */
async function count(request, url, env, os, version) {
  if (!env.DOWNLOADS) return;
  try {
    const prefix = isRealDownload(request, url) ? 'dl' : 'dlx';
    const now = new Date();
    const key = `${prefix}:${now.toISOString().slice(0, 10)}:${os}:${version || 'unknown'}:${crypto.randomUUID()}`;
    await env.DOWNLOADS.put(key, now.toISOString(), {
      expirationTtl: 60 * 60 * 24 * 400, // ~13 ay
    });
  } catch {
    // Sayım asla indirmeyi engellememeli.
  }
}

/* GERÇEK İNDİRME Mİ? (2026-12-22) — `dl:` gerçek indirme, `dlx:` ayıklanan istek.
 *
 * Kurallar michord.com sayacıyla aynı, iki sitenin sayısı karşılaştırılabilsin:
 * bot, komut satırı aracı (curl — kendi denemelerimiz de), HEAD, tarayıcının
 * önyüklemesi, yarıda kalanın sürdürülmesi ve birkaç baytlık yoklama sayılmaz.
 * ?cb=… ile yapılan elle doğrulama da sayılmaz.
 *
 * Ek kural, SAHTE CHROME: botların bir kısmı kendini Chrome diye tanıtır. Gerçek
 * Chrome 80+ (Edge, Opera, Brave de) HTTPS'te her istekte Sec-Fetch-Mode yollar,
 * <a download> tıklamasında da (ölçüldü: navigate). Başlık yoksa istek Chrome'dan
 * değildir. Safari ve Firefox'ta ölçülmedi; onlara uygulanmaz, sayılırlar.
 *
 * Yönlendirme HERKESE aynen yapılır; ayıklama yalnız hangi ön ekle yazılacağını
 * seçer. Şüphede kalınan istek SAYILIR.
 *
 * ⚠️ GİZLİLİK: tarayıcı kimliği yalnız o an okunur, HİÇBİR YERE yazılmaz; ayıklama
 * sebebi de anahtara konmaz. gizlilik.html "yalnızca zaman damgası tutulur" diyor. */
const TOOL_UA = /curl|wget|python|httpie|go-http|java\/|okhttp|libwww|axios|node-fetch|undici|powershell/i;
const BOT_UA = /bot|crawl|spider|slurp|preview|monitor|uptime|headless|lighthouse|facebookexternalhit|embed/i;

function isRealDownload(request, url) {
  if (request.method !== 'GET' || url.searchParams.has('cb')) return false;

  const ua = request.headers.get('User-Agent') || '';
  if (!ua || TOOL_UA.test(ua) || BOT_UA.test(ua)) return false;

  const chrome = /\bChrome\/(\d+)/.exec(ua);
  if (chrome && Number(chrome[1]) >= 80 && !request.headers.get('Sec-Fetch-Mode')) return false;

  const purpose = `${request.headers.get('Sec-Purpose') || ''} ${request.headers.get('Purpose') || ''}`;
  if (/prefetch|prerender/i.test(purpose)) return false;

  const range = request.headers.get('Range');
  if (range) {
    const m = /^bytes=(\d*)-(\d*)/.exec(range.trim());
    if (!m || m[1] !== '0') return false;                      // kaldığı yerden sürdürme
    if (m[2] !== '' && Number(m[2]) < 1048576) return false;   // 0-1 gibi minik yoklama
  }
  return true;
}

function redirect(url, extra = {}) {
  return new Response(null, {
    status: 302,
    headers: {
      Location: url,
      // Sürüm değişince tarayıcı eski hedefi hatırlamasın.
      'Cache-Control': 'no-store',
      // Bu yollar sayfa değil; arama sonuçlarında görünmesinler.
      'X-Robots-Tag': 'noindex',
      ...extra,
    },
  });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    /* --- HTTPS zorunlu ----------------------------------------------------
     * Cloudflare'in "Always Use HTTPS" anahtarı kapalı olduğu için düz HTTP
     * isteği buraya kadar geliyordu (ölçüldü: http://voxomix.com → 200).
     * HSTS başlığı ancak tarayıcı siteyi BİR KEZ https'ten gördükten sonra
     * korur; ilk ziyaret http'den gelirse araya girilebilir. Bu yüzden
     * yönlendirmeyi panel anahtarına bırakmayıp burada, depoda tutuyoruz.
     * Şemayı iki kaynaktan okuyoruz: `cf-visitor` ziyaretçinin Cloudflare'e
     * bağlandığı gerçek şemayı verir, `url.protocol` ise yedek. */
    const visitorScheme = (() => {
      try { return JSON.parse(request.headers.get('cf-visitor') || '{}').scheme; }
      catch (e) { return null; }
    })();
    const isLocal = url.hostname === 'localhost' || url.hostname === '127.0.0.1';
    if (!isLocal && (visitorScheme === 'http' || url.protocol === 'http:')) {
      url.protocol = 'https:';
      return Response.redirect(url.toString(), 301);
    }

    const match = url.pathname.match(/^\/download\/([a-z0-9]+)\/?$/i);

    if (match) {
      const raw = match[1].toLowerCase();
      const os = TARGETS[raw] ? raw : ALIASES[raw];
      if (!os) return redirect(new URL('/#download', url).toString());

      const asset = await resolveAsset(os);
      if (!asset) return redirect(FALLBACK);

      ctx.waitUntil(count(request, url, env, os, asset.version));
      return redirect(asset.url, { 'X-VoxoMix-Version': asset.version || '' });
    }

    // /download veya /download/ → ana sayfadaki indirme bölümü
    if (/^\/download\/?$/.test(url.pathname)) {
      return redirect(new URL('/#download', url).toString());
    }

    return env.ASSETS.fetch(request);
  },
};
