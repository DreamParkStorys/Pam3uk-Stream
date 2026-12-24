# Pam3uk Stream

> **Sürüm:** 0.0.7 (versionCode 7) — **Son güncelleme:** 2026-12-24
> **Paket adı:** `com.pam3uk.stream`
> **Platform:** Android TV / Android telefon (minSdk 28, targetSdk 34, yatay arayüz, D-pad + dokunmatik)
> **Lisans:** MIT (bkz. `LICENSE`)

---

## 1. Proje Adı

**Pam3uk Stream** — Android TV ve mobil cihazlar için bağımsız bir medya oynatıcı uygulaması; ayrıca kendi paketlenmiş kanal verisi ve kendi GitHub dağıtım sistemine sahip bir açık kaynak proje.

Proje klasörü: `D:\AI - PROJELERIM\PAMUK STREAM 2`

---

## 2. Kullanım Amacı

- Kullanıcının kendi tercih ettiği canlı TV ve radyo akışlarını tek uygulamadan izlemesi/dinlemesi.
- Kanal verisini **paketlenmiş** (AES-256 ile kodlanmış) bir dosya hâlinde GitHub'dan almak; veri güncellendiğinde uygulamadaki listenin kendiliğinden yenilenmesini sağlamak.
- Kullanıcının kendi M3U/M3U8 listelerini ekleyip kullanmasını sağlamak.
- Uygulama sürümlerini GitHub Releases üzerinden dağıtmak ve yeni sürüm çıktığında kullanıcıyı haberdar etmek.

---

## 3. Kullanım Alanları

| Alan | Açıklama |
|---|---|
| Android TV / Google TV kutuları | Uzaktan kumanda (D-pad) ile yatay tam ekran kullanım |
| Android telefon / tablet | Dokunmatik kullanım; telefondan TV'ye M3U gönderme (yerel web arayüzü) |
| M3U listesi kullanıcıları | Kendi listesini ekleyip kategori, favori ve arama ile kullanma |
| Radyo dinleme | 155 istasyonluk paketlenmiş radyo verisi |
| Yedekleme / geri yükleme | Favoriler ve ayarların `pam3uk_tv_backup.txt` ile yedeklenmesi |

---

## 4. Yapabildikleri (Yetenek Listesi)

### 4.1 Oynatma
- 133 canlı TV kanalı (ana akış) ve 417 akış bağlantısı (alternatif/720p/480p yedekler dâhil) — uygulamaya gömülü `channels.enc` paketinden.
- 155 radyo istasyonu, 227 akış bağlantısı — gömülü `radios.enc` paketinden.
- HLS (`.m3u8`), DASH (`.mpd`) ve progresif (`.mp4`/`.mkv`) akış desteği; türe göre otomatik algılama.
- Kanal başına birden fazla akış kaynağı ve **otomatik yedek kaynağa geçiş**.
- Kaynağa özel `Referer`/`Origin` başlıkları (TRT, ATV, Kanal D, Show TV, Star, TV8, NOW, Halk TV vb.).
- ExoPlayer (Media3 1.4.1); donanım/yazılım çözücü yedeği, canlı yayını duraklatma, çözünürlük rozeti, radyo için medya oturumu.
- Çoklu görünüm, uyku zamanlayıcısı, favoriler, son izlenenler, arama, kategori filtreleri.

### 4.2 Kaynak ve Liste Yönetimi
- **Paketlenmiş kanal verisi (`PAM3UK_ENC_V1`)** — AES-256-CBC + SHA-256; dosya GitHub'dan (raw veya jsDelivr yedekli) indirilir, yerel önbelleğe (`pam3uk_channels_cached.enc`) alınır; ağ yoksa gömülü kopya kullanılır.
- Uygulama içi "kanal verisi URL'si" ayarı (kullanıcı kendi paket adresini girebilir).
- M3U/M3U8 listesi ekleme: URL ile, dosyadan (dahili dosya seçici) veya ham metin yapıştırarak.
- Telefondan TV'ye gönderim: yerel web sunucusu (`LocalTransferWebServer`) üzerinden M3U/M3U8 listesi, Xtream hesabı ve yedek yükleme.
- EPG (XMLTV) rehberi, hatırlatıcılar, ebeveyn kilidi (PIN), gizli/bozuk kilitli kanallar, kanal düzenleme.
- Yerel uzaktan kumanda protokolü (`pam3ukstream://` şeması, `_pam3ukstream._tcp` keşfi).

### 4.3 Dağıtım ve Güncelleme
- Sürüm denetimi: `api.github.com/repos/<kullanici>/Pam3uk-Stream-Data/releases/latest` — yeni sürüm varsa uygulama "Yeni sürüm var" mesajı verir ve release sayfasını açar.
- Sürüm paketi: GitHub Releases'e eklenen APK.
- Sürüm bilgisi uygulama içinde: "Pam3uk Stream • v0.0.7".

### 4.5 Menü ve Gezinme (v0.0.7)
- **Sol kayar menü** (5 sekme): Canlı TV · Radyo · Favorilerim · Oynatma Listeleri · **Ayarlar** (en altta; sabit menü bölümü ve ayırıcı çizgi kaldırıldı).
- **Sağ üst başlık**: saat + hızlı eylemler (test, 2x2 ekran, Ara, **Ayarlar**). Ayarlar simgesi saatin solundadır; radyo başlığında da aynı düzen vardır.
- **Ayarlar > Kısayollar**: Yayın Rehberi · M3U ve Dosya · Uyku.
- **Oynatıcı seçenekleri**: Kalite, Ses, Altyazı, Ölçek, Gece modu, Önceki kanal, PiP, 2x2 ekran, Kanal numarası, Kanalı gizle, **Yayın Rehberi**, **Uyku**, Oynatıcıdan çık.

### 4.6 Açılabilir / Kapanabilir Sol Menü (v0.0.7)
- Sol kayar menü artık açılıp kapanabilir; açılma/kapanma **yumuşak animasyonla** (genişlik animasyonu + kırpma) yapılır.
- **Kapalıyken:** ekranın sol kenarında dikey **"Menü"** butonu görünür (☰ simgesi + dikey M/E/N/Ü yazısı). Basınca menü sağa doğru açılır.
- **Açıkken:** menünün sağ kenarında **◀ (sola bakan ok)** dikey butonu görünür; basınca menü sola doğru kapanır.
- **Varsayılan durum: KAPALI.** Uygulama açıldığında ve tüm sayfalarda menü kapalı gelir; kullanıcı `☰ Menü` butonuyla açar, `◀` butonuyla kapatır.
- **Yumuşak kayma animasyonu (v0.0.7):** Açılırken sağa doğru 210dp'ye genişler, kapanırken 0dp'ye daralır (`ValueAnimator`, 280 ms, yavaşlayan eğri). Animasyon `Pam3ukMenuAnim` + `Pam3ukBridge.railWidthState` üzerinden çalışır; Compose animasyon API'si kullanılmaz (v0.0.3–0.0.4'teki çökmenin nedeni buydu).
- **Buton (v0.0.7):** Menü **kapalıyken** yalnızca **">" (sağ ok)** simgesi; **açıkken** yalnızca **"<" (sol ok)** simgesi. Yazı yok.
- **Açılış (splash, v0.0.7):** Uygulama açılırken koyu arka plan üzerinde `logo.png` amblemi gösteren logolu açılış ekranı gelir (≈1,8 sn, yumuşak sönerek kapanır); ardından karşılama ekranı açılır.
- **Karşılama (Ana Ekran) menüsü (v0.0.7):** Açılır/kapanır menü ve `>` / `<` butonu karşılama ekranında da vardır; menü varsayılan kapalıdır.
- **Açılış ekranı (v0.0.7):** Karşılama/landing ekranı geri getirildi. İlk açılışta önce açılış ekranı görünür; "Canlı TV" ile devam edilince menülü ana ekran (menü kapalı) açılır.
- Menü başlangıçta açık gelir; tüm sayfalarda (açılış/landing ekranı dâhil) aynı davranış geçerlidir.
- Teknik: `Pam3ukBridge.menuOpenState` (Compose `MutableState<Boolean>`), `Pam3ukMenuUi.railWidthDP` (`animateDpAsState` ile 210dp ↔ 0dp), `Pam3ukMenuUi.MenuToggle` + `Pam3ukToggleMenuLambda`; `LandingAndChannelScreensKt` içinde menü çağrısının hemen sağında toggle butonu.
- **v0.0.7:** Ayrı açılış (landing) ekranı kaldırıldı; uygulama açılır açılmaz menülü ana ekran (Canlı TV) gelir, menü butonu ilk andan itibaren görünür.

### 4.7 Otomatik Güncelleme İndirme (v0.0.7)
- **Ayarlar > Hakkında / Güncelleme** bölümünde yeni sürüm bulunduğunda iki buton görünür: "Sürüm Sayfasını Aç" ve **"Güncellemeyi İndir ve Kur"**.
- "Güncellemeyi İndir ve Kur" tıklanınca uygulama arka planda GitHub'daki en son release'in APK'sını indirir (`getExternalFilesDir/Pam3ukStream-update.apk`), ardından sistem kurulum ekranını açar. Tarayıcı veya manuel dosya indirme gerekmez.
- Android 8+ için `REQUEST_INSTALL_PACKAGES` izni ve `FileProvider` (`com.pam3uk.stream.fileprovider`) eklendi. Kurulum ekranında ilk seferde "Bu kaynaktan bilinmeyen uygulamalara izin ver" onayı gerekebilir.
- İndirme sırasında/bittiğinde ekranda kısa bilgi mesajı (toast) gösterilir.

### 4.4 Marka
- Tüm arayüz, bildirim, hata raporu, yedek dosyası, tercih anahtarları ve web arayüzünde tutarlı "Pam3uk/pam3uk" adlandırması.
- Uygulama adı: **Pam3uk Stream**.
- Logo (`logo.png`): ana ekran ikonu (adaptive icon, tüm yoğunluklar + monochrome), Android TV banner, poster yedeği, uygulama içi amblem + "PAM3UK STREAM" yazı markası, bildirim küçük ikonu, web arayüzü logosu.

---

## 5. Kullanım Yöntemi (Kılavuz)

### 5.1 Kurulum
1. `Pam3ukStream-0.0.7.apk` dosyasını Android TV kutusuna veya telefona kopyalayın (veya GitHub Releases sayfasından indirin).
2. "Bilinmeyen kaynaklardan yükleme" iznini verip APK'yı kurun.
3. Uygulama "Pam3uk Stream" adıyla, `logo.png` ikonuyla kurulur.

### 5.2 İlk Açılış
- Uygulama açılırken gömülü paketi yükler; internet varsa GitHub'daki güncel paketi çeker (başarısız olursa gömülü/önbellek kopyası kullanılır).
- Ana ekranda kanal listesi, kategoriler ve arama görünür. Kumandayla yön tuşları + OK ile gezinilir.

### 5.3 Kanal İzleme
- Kanala OK → oynatma başlar. Akış gelmezse uygulama sıradaki alternatif kaynağa kendiliğinden geçer.
- Oynatıcı OSD menüsünden: kaynak değiştirme, ses/altyazı, en-boy oranı, kalite, çoklu görünüm, uyku zamanlayıcısı.
- Radyo bölümünden istasyon seçilerek dinlenebilir.

### 5.4 M3U Listesi Ekleme
- **Ayarlar / M3U Yönetimi** bölümünden:
  - "URL ile ekle": `https://ornek.com/liste.m3u` yapıştırın,
  - "Dosyadan ekle": cihazdaki `.m3u` dosyasını seçin,
  - "Metin yapıştır": `#EXTM3U...` içeriğini yapıştırın.
- Aynı işlemler telefondan TV'ye gönderim web arayüzünden de yapılabilir (TV ile aynı Wi-Fi ağı gerekir; adres uygulamada gösterilir).

### 5.5 Veri Paketi (Geliştirici / Yayıncı)
- Paket dosyaları: `Pam3uk_Encrypted_Source\channel\channels.enc` ve `radios.enc`.
- Kodlama aracı: `python tools\encrypt.py --in channels.json --out channel\channels.enc` (anahtar `_private\key.txt` veya `PAM3UK_KEY` ortam değişkeni).
- Çözme: `python tools\encrypt.py --decrypt --in channel\channels.enc --out channels.json`.
- GitHub'a yükleme: `_work\publish_github.py` (PAT gerekli). Yeni sürüm: `_work\github_config.json` içindeki `version_name/version_code` güncelle → `_work\apply_github.py` → release.

### 5.6 Yedekleme
- Ayarlar → Yedekle: `Download/pam3uk_tv_backup.txt` oluşturulur. Geri yükleme aynı menüden veya web arayüzünden yapılır.

---

## 6. Proje Klasör Yapısı

```
PAMUK STREAM 2\
├── README.md                     ← bu dosya (proje tanıtımı, kılavuz)
├── PROGRESS.md                   ← ilerleme, değişiklik günlüğü, final prompt
├── LICENSE                       ← MIT lisansı
├── .gitignore                    ← yerel çalışma alanı / ikili / gizli dosyaları dışarıda tutar
├── .env.example                  ← ortam değişkenleri örneği (GH_TOKEN, PAM3UK_KEY)
├── tools\encrypt.py              ← veri paketi kodlama/çözme aracı
├── logo.png                      ← Pam3uk Stream logosu (kaynak görsel)
├── <taban>.apk                   ← temel alınan orijinal APK (yalnızca yerel, git dışı)
├── <taban>_base\                 ← orijinal APK'nın ham içeriği (yalnızca yerel, git dışı)
├── Pam3uk_Kaynaklar\             ← yerel çalışma çıktıları (M3U + JSON, git dışı)
├── Pam3uk_Encrypted_Source\      ← Pam3uk-Stream-Data deposu (paketler + release)
│   ├── channel\channels.enc      ← kodlanmış kanal verisi (PAM3UK_ENC_V1)
│   ├── channel\radios.enc        ← kodlanmış radyo verisi
│   ├── _private\key.txt          ← GİZLİ anahtar (git dışı, repoya girmez)
│   ├── tools\encrypt.py          ← yerel araç kopyası (git dışı)
│   ├── README.md  LICENSE  .gitignore
└── _work\                        ← yerel çalışma alanı (git dışı)
    ├── apktool_out\              ← düzenlenebilir APK kaynak ağacı
    ├── apktool_base\             ← düzenleme öncesi yedek kaynak ağacı
    ├── jadx_out\                 ← okunabilir decompile çıktısı (analiz için)
    ├── channels.json / radios.json
    ├── apply_github.py           ← URL/anahtar/sürüm uygula + APK derle
    ├── publish_github.py         ← GitHub depoları + dosyalar + release + APK yükle
    ├── github_config.json        ← GitHub kullanıcı/repo/sürüm ayarı
    ├── make_assets.py            ← logo.png'den marka görsellerini üretir
    ├── make_m3u.py               ← JSON → M3U dönüştürücü
    └── rebrand_text.py           ← marka metin/isim dönüşümü
```

> Çıktı APK'sı: proje kökünde **`Pam3ukStream-0.0.7.apk`** (`*.apk` git dışıdır; GitHub Release'e yüklenir).
> **Yayın adresleri:** kod/doküman → `github.com/DreamParkStorys/Pam3uk-Stream` · veri + sürümler → `github.com/DreamParkStorys/Pam3uk-Stream-Data` (release `v0.0.7`)
> Ham veri: `raw.githubusercontent.com/DreamParkStorys/Pam3uk-Stream-Data/main/channel/channels.enc` · CDN yedek: `cdn.jsdelivr.net/gh/DreamParkStorys/Pam3uk-Stream-Data@main/channel/channels.enc`

---

## 7. Derleme Ortamı ve Komutlar

| Bileşen | Konum / sürüm |
|---|---|
| JDK | `C:\Android\jdk-17.0.20.1+1` (Temurin 17) |
| Android SDK | `C:\Android\sdk` (build-tools 34.0.0, platform-tools) |
| apktool | `C:\Android\tools\apktool.jar` (3.0.3), framework: `C:\Android\tools\apktool-framework` |
| jadx | `C:\Android\tools\jadx` (1.5.7) |
| İmza | `%USERPROFILE%\.android\debug.keystore` (debug anahtarı) |
| Python | 3.12 (`Crypto`, `PIL`, `requests` kurulu) |

**Tek komutla yeniden üretim (URL'ler + sürüm + APK):**
```powershell
python _work\apply_github.py
```
**Sadece kaynak ağacını güncelle (APK derlemeden):**
```powershell
python _work\apply_github.py --no-build
```
**GitHub'a yayınla (PAT ile):**
```powershell
$env:GH_TOKEN = "YOUR_GITHUB_PAT"
python _work\publish_github.py
```

---

## 8. Veri Paketi Biçimi (Özet)

```
PAM3UK_ENC_V1: + Base64( 16 bayt rastgele IV || AES-256-CBC( PKCS5, anahtar = SHA-256(gizli anahtar) ) )
```
- Gizli anahtar: `Pam3uk_Encrypted_Source\_private\key.txt` (git dışı; depoya yüklenmez).
- Uygulama tarafı: `DynamicChannelsJsonService.smali` içindeki anahtar sabiti, önek ve iki URL (raw + jsDelivr yedeği).
- Amaç: veri dosyasının bütünlüğünü ve düzenini korumak; dosya düz metin olarak dağıtılmaz.

---

## 9. Bilinen Notlar / Sınırlar

- APK debug anahtarıyla imzalanmıştır; mağaza dağıtımı için release imzası gerekir.
- Güncelleme denetimi yeni sürümü indirip kurmaz; "Yeni sürüm var" bildirimi verip GitHub release sayfasını açar.
- GitHub deposu **public** olmalıdır (APK token'sız okuyabilmesi için).
- Oynatma gecikmesiyle ilgili bilinen nedenler ve planlanan iyileştirmeler `PROGRESS.md` "Hız / Gecikme Analizi" bölümündedir.
- Cihaz/emülatör bağlı olmadığı için çalışma zamanı testi yapılmamıştır; ilk kurulumda manuel kontrol önerilir.
- Yayın akışlarının ve üçüncü taraf hizmetlerin kullanım koşullarına uymak kullanıcının sorumluluğundadır.
