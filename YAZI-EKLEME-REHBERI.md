# Site Rehberi — REBA Hukuk

Site artık **Jekyll** ile çalışıyor. GitHub Pages bunu kendiliğinden derler; sizin ek bir şey kurmanıza gerek yok. Eskisi gibi VS Code'da değişiklik yapıp GitHub'a göndermeniz (commit + push) yeterli. Gönderdikten 1–2 dakika sonra site güncellenir.

> Derleme hata verirse eski site yayında kalır. GitHub'da depo sayfasındaki **Actions** sekmesinde kırmızı çarpı görürseniz tıklayıp hata mesajına bakabilirsiniz.

---

## 1. Yeni blog yazısı eklemek

1. `_sablon/blog-yazisi-sablonu.md` dosyasını kopyalayın.
2. Kopyayı `_gorusler` klasörüne yapıştırın (blog yazıları bu klasörde durur).
3. Dosya adını yazının konusuna göre değiştirin. **Türkçe karakter ve boşluk kullanmayın**, kelimeleri tire ile ayırın:
   `_gorusler/kira-artis-orani-degerlendirme.md`
   Bu ad yazının adresi olur: `rebahukuk.com.tr/hukuk-blog/kira-artis-orani-degerlendirme/`
4. Üstteki iki `---` çizgisi arasındaki bilgileri doldurun:

```
---
title: "Yazının başlığı"
date: 2026-12-20
description: "Bir-iki cümlelik özet (Google'da ve kartlarda görünür)."
yazar: "Av. Ad SOYAD"
---
```

5. Alt kısma yazının metnini yazın, kaydedin, GitHub'a gönderin.

Yazı otomatik olarak **Hukuk Blog** sayfasına, ana sayfadaki **Yayınlarımız** bölümüne ve site haritasına eklenir.

## 2. Hukuk bülteni haberi eklemek

Aynı adımlar; yalnızca `_sablon/hukuk-bulteni-sablonu.md` dosyasını kopyalayıp `_bulten` klasörüne koyun. Haberin kaynağını göstermek isterseniz:

```
kaynak: "https://www.resmigazete.gov.tr/..."
kaynak_ad: "Resmî Gazete, 20.12.2026"
```

## 3. Taslak olarak bekletmek

Bir yazıyı henüz yayımlamak istemiyorsanız bilgi bölümüne şu satırı ekleyin:

```
published: false
```

Yayımlamak istediğinizde satırı silin. (`_gorusler` klasöründeki üç eski yazı başlığı bu şekilde taslak olarak duruyor; metinlerini yazıp bu satırı silmeniz yeterli.)

## 4. Yazı içinde biçimlendirme (Markdown)

| Yazdığınız | Görünen |
|---|---|
| `## Ara başlık` | Büyük ara başlık |
| `### Alt başlık` | Küçük ara başlık |
| `**kalın**` | **kalın** |
| `*italik*` | *italik* |
| `- madde` | Madde işaretli liste |
| `1. madde` | Numaralı liste |
| `> alıntı` | Kanun maddesi / karar alıntısı kutusu |
| `[bağlantı metni](https://...)` | Bağlantı |

Paragraflar arasında bir boş satır bırakın.

## 5. Sık değişen bilgiler nerede?

| Ne değiştirmek istiyorsunuz? | Dosya |
|---|---|
| Telefon, adres, e-posta, çalışma saatleri, sosyal medya | `_config.yml` |
| Çalışma alanları (başlık, açıklama, maddeler) | `_data/alanlar.yml` |
| Ekip (ad, unvan, fotoğraf, kısa özgeçmiş) | `_data/ekip.yml` (fotoğraflar `assets/img/ekip/`) |
| Üst menü | `_data/menu.yml` |
| Ana sayfa metinleri | `index.html` |
| KVKK, çerez, yasal uyarı metinleri | `kvkk-aydinlatma-metni.md`, `cerez-politikasi.md`, `yasal-uyari.md` |
| Renkler ve görünüm | `assets/css/site.css` |

Yeni ekip fotoğrafı eklerken dikey (4:5 oranında, en az 480×600 piksel) fotoğraf kullanın.
