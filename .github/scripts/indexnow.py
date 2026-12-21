"""Değişen dosyaları site adreslerine çevirip IndexNow'a bildirir.

- _gorusler/x.md -> /hukuk-blog/x/   (+ /hukuk-blog/ ve ana sayfa)
- _bulten/x.md   -> /hukuk-bulteni/x/ (+ /hukuk-bulteni/ ve ana sayfa)
- kökteki sayfa.html / sayfa.md -> /sayfa/  (index.html -> /)
- _data, _includes, _layouts, _config.yml, assets, .github: site geneli değişiklik -> tüm sitemap
Yalnızca canlı sitemap'te bulunan adresler gönderilir (taslaklar ve silinen sayfalar elenir).
"""
import json
import re
import sys
import time
import urllib.request

SITE = "https://rebahukuk.com.tr"
HOST = "rebahukuk.com.tr"
KEY = "38b6ed89a678fbc21624abd9a65a64ae"
GENEL = ("_data/", "_includes/", "_layouts/", "assets/", "_config.yml", ".github/")


def oku(url):
    req = urllib.request.Request(url, headers={"User-Agent": "rebahukuk-indexnow"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def sitemap():
    xml = oku(f"{SITE}/sitemap.xml?t={int(time.time())}")
    return set(re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml))


def hedefler(dosyalar):
    if "__TUMU__" in dosyalar or any(d.startswith(GENEL) for d in dosyalar):
        return None  # tüm site
    urls = set()
    for d in dosyalar:
        if not (d.endswith(".md") or d.endswith(".html")):
            continue
        ad = d.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        if d.startswith("_gorusler/"):
            urls |= {f"{SITE}/hukuk-blog/{ad}/", f"{SITE}/hukuk-blog/", f"{SITE}/"}
        elif d.startswith("_bulten/"):
            urls |= {f"{SITE}/hukuk-bulteni/{ad}/", f"{SITE}/hukuk-bulteni/", f"{SITE}/"}
        elif "/" not in d:
            urls.add(f"{SITE}/" if ad == "index" else f"{SITE}/{ad}/")
    return urls


def main():
    dosyalar = [s.strip() for s in open(sys.argv[1], encoding="utf-8") if s.strip()]
    istenen = hedefler(dosyalar)
    if istenen is not None and not istenen:
        print("Bildirilecek sayfa yok.")
        return

    # GitHub Pages derlemesi için bekle; yeni yazılar sitemap'e girene kadar dene.
    time.sleep(60)
    for deneme in range(10):
        harita = sitemap()
        hedef = harita if istenen is None else istenen & harita
        eksik = set() if istenen is None else {
            u for u in istenen if re.search(r"/hukuk-(blog|bulteni)/[^/]+/$", u)
        } - harita
        if not eksik:
            break
        print(f"Henüz yayında değil, bekleniyor: {sorted(eksik)}")
        time.sleep(30)

    if not hedef:
        print("Sitemap'te eşleşen sayfa yok (taslak olabilir).")
        return

    govde = json.dumps({
        "host": HOST,
        "key": KEY,
        "keyLocation": f"{SITE}/{KEY}.txt",
        "urlList": sorted(hedef),
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=govde,
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow yanıtı: {r.status} — {len(hedef)} adres bildirildi")
    for u in sorted(hedef):
        print(" ", u)


if __name__ == "__main__":
    main()
