# Pam3uk Stream — İlerleme ve Değişiklik Günlüğü

> **Güncel sürüm:** 0.0.7 (versionCode 7) · **Doküman revizyonu:** 2026-12-24 (logolu açılış ekranı, landing menüsü, '>' / '<' butonu)
> **Son güncelleme:** 2026-12-23
> **Proje klasörü:** `D:\AI - PROJELERIM\PAMUK STREAM 2`
> **Durum:** Yayınlandı. İki GitHub deposu (`DreamParkStorys/Pam3uk-Stream` ve `DreamParkStorys/Pam3uk-Stream-Data`) oluşturuldu, dosyalar yüklendi, `v0.0.1` release'i ve APK eklendi; ham veri URL'si ve CDN yedeği HTTP 200 döndürüyor.

---

## 1. Çalışma Kuralları (Katı Kurallar)

1. İletişim ve sohbet **daima Türkçe** olacak.
2. Her oturum başında proje klasöründeki **`README.md`** ve **`PROGRESS.md`** okunacak.
3. Her revizyon, iyileştirme ve ilaveden sonra bu iki dosya **tarih + sürüm** yazılarak güncellenecek.
4. `README.md`: proje adı, kullanım amacı, kullanım alanları, yetenek listesi, kullanım kılavuzu ve klasör yapısını içerir.
5. `PROGRESS.md`: son değişiklikler (hata giderme, revizyon, ilave), güncel durum ve **sıfırdan yeniden tasarım için final prompt** içerir.
6. Gizli anahtar (`_private\key.txt`), `.env` ve düz metin yayın listeleri public repolara yüklenmez; `.gitignore` ile korunur.
7. APK kaynak ağacı `_work\apktool_out` üzerinden düzenlenir; derleme `_work\apply_github.py` ile yapılır.

---

## 2. Güncel Durum (Anlık)

| Başlık | Durum |
|---|---|
| Temel alınan APK | Orijinal taban APK (v0.0.1) — yerel, git dışı |
| Düzenlenebilir kaynak ağacı | `_work\apktool_out` (Pam3uk markalı, sürüm 0.0.1, URL'ler `DreamParkStorys/Pam3uk-Stream-Data`) — git dışı |
| Analiz çıktısı | `_work\jadx_out` (Java decompile) — git dışı |
| Uygulama adı / paket | **Pam3uk Stream** / `com.pam3uk.stream` |
| Logo | `logo.png` → tüm ikon/banner/amblem/yazı markası/web logosu |
| Paketlenmiş veri | `PAM3UK_ENC_V1:` + SHA-256 anahtar (gömülü `assets/channels.enc`, `radios.enc` + `Pam3uk_Encrypted_Source\channel\`) |
| Yerel M3U/JSON çıktıları | `Pam3uk_Kaynaklar\` — git dışı |
| GitHub ayarı | `_work\github_config.json` → `owner: "DreamParkStorys"`, `repo: "Pam3uk-Stream-Data"`, `branch: "main"` |
| Depo mimarisi | **İki public depo (yayında):** `DreamParkStorys/Pam3uk-Stream` (kod/doküman) + `DreamParkStorys/Pam3uk-Stream-Data` (veri + Release/APK) |
| Yerel git | `Pam3uk-Stream` (kök) ve `Pam3uk-Stream-Data` (`Pam3uk_Encrypted_Source\`) — `origin/main` ile senkron; `origin` uzak adresleri tanımlı |
| Çıktı APK | **`Pam3ukStream-0.0.7.apk`** kökte (git dışı) ve GitHub `v0.0.7` release'inde |
| Veri URL'leri | Ham: `raw.githubusercontent.com/DreamParkStorys/Pam3uk-Stream-Data/main/channel/channels.enc` · CDN yedek: `cdn.jsdelivr.net/gh/DreamParkStorys/Pam3uk-Stream-Data@main/channel/channels.enc` |
| Bekleyen iş | Güvenlik: kullanıcı PAT'i GitHub'dan iptal etmeli. Sonraki hedef: menü / M3U revizyonu ve hız iyileştirmeleri |

---

## 3. Değişiklik Günlüğü

### v0.0.7 — 2026-12-24 (logolu açılış ekranı + karşılama ekranında menü + '>' / '<' butonu)

- **Logolu açılış (splash):** `Pam3ukSplashKt.show(Activity)` — `MainActivity.onCreate` içinde `setContent` sonrasında çağrılır. `android.R.id.content` üzerine tam ekran `ImageView` ekler: arka plan `#0A0A14`, görsel `R.drawable.pam3uk_mark` (512px logo, `CENTER_INSIDE`, 120dp iç boşluk). 1400 ms görünür kalır, 400 ms'de `alpha → 0` ile söner (`ViewPropertyAnimator.withEndAction` → `Pam3ukSplashKt$1` view'ı kaldırır). Tüm istisnalar yakalanır (splash başarısız olsa bile uygulama açılışı etkilenmez).
- **Karşılama (Ana Ekran) menüsü:** `Pam3ukLandingMenuKt.LandingMenu(state, focusRequester, composer)` eklendi; `LandingAndChannelScreensKt$Pam3ukLandingScreen$4.invoke` içinde Column tamamlandıktan sonra (`:goto_12` öncesi) çağrılır. `TvSideNavigationRail` + `Pam3ukMenuUi.MenuToggle` çizer. Yeni lambdalar: `Pam3ukSelectTabLambda` (F1 → `viewModel.selectTab`), `Pam3ukNoOpLambda` (F0), `Pam3ukRailFocusLambda` (F1); uyku için mevcut `Pam3ukSleepOptionLambda` kullanıldı.
- **Buton:** `Pam3ukMenuUi.MenuToggle` — açıkken `getKeyboardArrowLeft` (<), kapalıyken `getKeyboardArrowRight` (>); metin boş (`""`). Önceki dikey "MENÜ" yazısı kaldırıldı.
- **Hata giderme (derleme):** `LandingAndChannelScreensKt$Pam3ukLandingScreen$4` içindeki çağrıda `p2` 35c listede kullanılamıyordu → `move-object/from16 v3, p2` + `invoke-static {v1, v2, v3, v4}`; `Pam3ukLandingMenuKt.LandingMenu` içinde `.locals 16` ile p* kaydedicileri v16+ olduğundan parametreler `move-object/from16` ile düşük kaydedicilere taşındı ve `invoke-static/range {v0..v15}` kullanıldı.
- **Sürüm:** `github_config.json` 0.0.7 / versionCode 7 / v0.0.7. APK: `Pam3ukStream-0.0.7.apk`. Yama: `_work/patch_007.py`.

### v0.0.6 — 2026-12-24 (landing geri, varsayılan kapalı menü, temiz buton, yumuşak kayma animasyonu)

- **Açılış ekranı geri geldi:** `LandingAndChannelScreensKt` içindeki `showLandingScreen` dallanması tekrar `if-eqz v0, :cond_1b` yapıldı. İlk açılışta karşılama ekranı görünür; devam edilince menülü ana ekran gelir.
- **Menü varsayılan KAPALI:** `Pam3ukBridge.menuOpenState` başlangıç değeri `true` → `false`; `railWidthState` başlangıç değeri `0f`. Her sayfada menü kapalı gelir, kullanıcı butonla açar/kapatır.
- **Buton temizlendi:** `Pam3ukMenuUi.MenuToggle` yeniden yazıldı. Kapalıyken **yalnızca dikey "M/E/N/Ü" yazısı** (ikon = null, üçgen yok); açıkken **yalnızca `getKeyboardArrowLeft` ok simgesi** (yazı = ""). Önceki sürümdeki `◀` (U+25C0) üçgen metni ve çift sembol kaldırıldı.
- **Yumuşak kayma animasyonu (güvenli yol):** Compose `animateDpAsState` çağrısı v0.0.3–v0.0.4'te çökmeye neden olduğu için kaldırılmıştı. Bu kez framework `android.animation.ValueAnimator` kullanıldı:
  - `Pam3ukBridge.railWidthState` — `MutableState<Float>` (0f–210f), rail genişliği buradan okunur.
  - `Pam3ukMenuAnim.toggle()` — `menuOpenState`'i çevirir, hedef genişliği (210f / 0f) belirler.
  - `Pam3ukMenuAnim.animateTo(F)` — `ValueAnimator.ofFloat(temizdeğer, hedef)`, 280 ms, `DecelerateInterpolator`, her karede `Pam3ukMenuAnim$1.onAnimationUpdate` ile `railWidthState` güncellenir (recompose → genişlik değişir → kayma efekti). Önceki animasyon `cancel()` edilir; hata olursa doğrudan hedef değere atanır.
  - `Pam3ukToggleMenuLambda.invoke()` artık `Pam3ukMenuAnim.toggle()` çağırır.
  - `Pam3ukMenuUi.railWidthDP()` → `railWidthState` değerini `Dp` olarak döndürür (`TvCommonComponentsKt` içindeki `clipToBounds` + `width` zinciri değişmedi).
- **Derleme hatası:** `const/high16 v0, 0x4352` geçersizdi → `0x43520000` (210.0f) olarak düzeltildi.
- **Sürüm:** `github_config.json` 0.0.6 / versionCode 6 / v0.0.6. APK: `Pam3ukStream-0.0.6.apk`. Yama: `_work/patch_006.py`.

### v0.0.5 — 2026-12-24 (açılış çökmesi kararlılık yaması + çökme tanı kaydı)

- Kullanıcı raporu: v0.0.4 kurulunca uygulama açılmadan kapanıyor ("sürekli duruyor").
- Şüpheli nokta: v0.0.3'te `TvSideNavigationRail` içine eklenen animasyonlu genişlik çağrısı (`Pam3ukMenuUi.railWidthDP(Composer)` → `AnimateAsStateKt.animateDpAsState-AjpBEmI`). Bu, v0.0.3'te menü ilk çizildiğinde çökmeye, v0.0.4'te landing kaldırıldığı için açılışta çökmeye yol açıyor olabilir.
- Yapılan: `Pam3ukMenuUi.railWidthDP()` **Composer'siz, animasyonsuz** hale getirildi (açıkken 210dp, kapalıyken 0dp). `TvCommonComponentsKt` içindeki çağrı `invoke-static {}, ...->railWidthDP()F` olarak güncellendi. Menünün aç/kapan davranışı ve `◀`/`☰ Menü` butonları duruyor; kayma animasyonu geçici olarak yok.
- **Tanı:** `Pam3ukCrashDiag` + `Pam3ukCrashDiag$1` eklendi; `Pam3ukApp` başlangıcında `install(context)` çağrılıyor. Yakalanmamış bir istisna olursa yığın izi `Android/data/com.pam3uk.stream/files/pam3uk_crash_latest.txt` dosyasına yazılır (erişilemezse uygulamanın iç `files` klasörüne) ve ardından önceki (sistem) işleyiciye devredilir. Böylece sorun sürerse dosya içeriği ile kesin neden görülebilecek.
- Sürüm: `github_config.json` 0.0.5 / versionCode 5 / v0.0.5. APK: `Pam3ukStream-0.0.5.apk`. Yama: `_work/patch_005.py`.

### v0.0.4 — 2026-12-24 (çökme düzeltmesi + otomatik güncelleme indirme)

**Çökme nedeni ve düzeltme**
- v0.0.3'te bir seçeneğe girildiğinde uygulama kapanıyordu. Neden: `Pam3ukMenuUi.MenuToggle` metodunda `.locals 12` olmasına rağmen `v15` kaydedicisi kullanılmıştı → sınıf yüklenirken `VerifyError` ("uygulama durdu").
- Metot yeniden yazıldı: `.locals 8`, `const/16 v7, 0x8` doğrudan kullanıldı (v15 yok). Derleme ✓.
- Açılışta menü butonu görünmüyordu ve uygulama eski "landing" ekranıyla açılıyordu. Açılış/landing ekranı devre dışı bırakıldı (`Pam3ukTvRootScreen` içindeki `if (showLandingScreen)` kontrolü her zaman ana ekrana dal açacak şekilde `goto :cond_1b` yapıldı). Uygulama artık doğrudan menülü ana ekran (Canlı TV) ile açılır; `☰ Menü` butonu ilk andan itibaren sol kenardadır.

**Otomatik güncelleme (yeni sürüm indirme + kurulum ekranı)**
- Yeni `Pam3ukUpdater` sınıfı: `downloadAndInstall()` arka planda `Thread` açar, GitHub API `releases/latest` çağrısıyla ilk asset'in `browser_download_url` adresini alır, APK'yı `getExternalFilesDir/Pam3ukStream-update.apk` konumuna indirir ve `FileProvider` ile `ACTION_VIEW` (apk mime) kurulum ekranını açar. Tüm hatalar yakalanır ve `Toast` ile bildirilir.
- `Pam3ukUpdater$1` (Runnable) + `Pam3ukToastRunnable` (ana thread'de Toast gösterir) eklendi.
- `Pam3ukBridge.appContext` alanı eklendi; `Pam3ukAppKt.Pam3ukApp` içinde `LocalContext` ile atandı.
- Ayarlar > Hakkında/güncelleme satırında yeni sürüm varsa **"Güncellemeyi İndir ve Kur"** butonu (`ExternalSyntheticLambda900` → `Pam3ukUpdater.downloadAndInstall()`) eklendi.
- `AndroidManifest.xml`: `REQUEST_INSTALL_PACKAGES` izni + `androidx.core.content.FileProvider` (`com.pam3uk.stream.fileprovider`, `@xml/pam3uk_paths`). `res/xml/pam3uk_paths.xml` oluşturuldu (`external-files-path`).
- Not: İlk kurulumda sistem "Bu kaynaktan bilinmeyen uygulamalara izin ver" onayı isteyebilir.

**Sürüm:** `github_config.json` → `version_name` 0.0.4, `version_code` 4, `release_tag` v0.0.4; APK `Pam3ukStream-0.0.4.apk`. Yamalar: `_work/patch_fix_menu_004.py`, `_work/add_updater.py`.

### v0.0.3 — 2026-12-23 (açılabilir / kapanabilir sol menü)

- Sol kayar menü (side rail) artık **açılıp kapanabilir**; animasyonlu genişlik değişimi (`animateDpAsState`: açık 210dp ↔ kapalı 0dp) ve `clipToBounds` ile sağa/sola kayma efekti verildi. Tüm sayfalarda (açılış/landing dâhil) geçerli, çünkü kök ekrandaki tek `TvSideNavigationRail` çağrısı bu davranışı kullanır.
- **Yeni sınıflar:**
  - `Pam3ukBridge.menuOpenState` — `MutableState<Boolean>`, başlangıç değeri `true` (açık), `SnapshotStateKt.mutableStateOf$default` ile `<clinit>`'de oluşturulur.
  - `Pam3ukMenuUi.railWidthDP(Composer)F` — `menuOpenState` değerine göre 210dp/0dp hedef genişlik ve `AnimateAsStateKt.animateDpAsState-AjpBEmI` ile animasyonlu Dp değeri döndürür.
  - `Pam3ukMenuUi.MenuToggle(Composer;II)V` — durum açıkken `◀` (getKeyboardArrowLeft) dikey butonu, kapalıyken `☰ Menü` (getMenu; dikey yazı `M\nE\nN\nÜ`) butonunu `TvCompactChipButton` ile çizer.
  - `Pam3ukToggleMenuLambda` — `Function0`; `menuOpenState` değerini tersine çevirir.
- **Değişen dosyalar:**
  - `TvCommonComponentsKt.smali`: `TvSideNavigationRail` içindeki sabit `210dp` genişlik, `Pam3ukMenuUi.railWidthDP(...)` + `ClipKt.clipToBounds` ile değiştirildi.
  - `LandingAndChannelScreensKt.smali`: `TvSideNavigationRail(...)` çağrısının hemen ardından `Pam3ukMenuUi.MenuToggle(...)` çağrısı eklendi (menü açıkken sağ kenarında ◀, kapalıyken sol kenarda Menü).
- **Hata giderme:** `MenuToggle` içinde `p0`'ın `move-object v5, p0` (12x formatı, v0–v15) ile kullanılabilmesi için `.locals 16` → `.locals 12` yapıldı; `animateDpAsState` varsayılan bitmaskesi `0xe` kullanıldı.
- **Sürüm:** `github_config.json` → `version_name` 0.0.3, `version_code` 3, `release_tag` v0.0.3; APK `Pam3ukStream-0.0.3.apk` üretildi ve `v0.0.3` release'ine yüklendi.
- Yamalar: `_work/patch_collapsible_menu.py`.

### v0.0.2 — 2026-12-23 (menü yapısı revizyonu)

**Sol kayar menü**
- Menü yalnızca 5 sekmeden oluşur: **Canlı TV · Radyo · Favorilerim · Oynatma Listeleri · Ayarlar**. (`MainNavTab.$ENTRIES` bu 5 sekmeyle sınırlandı; `$VALUES` hâlâ 9 sekmeyi içerir, `values()` sıralaması bozulmadı.)
- **Kaldırılanlar:** Kanal Ara, Bölünmüş Ekran, Yayın Rehberi, M3U ve Dosya, sabit menü bölümü (ayırıcı çizgi + "Uyku" satırı).
- **Yeniden adlandırma:** "Özel M3U" → **"Oynatma Listeleri"**.
- **Ayarlar** en alta eklendi.

**Ayarlar menüsü**
- Yeni **"Kısayollar"** bölümü eklendi: **Yayın Rehberi**, **M3U ve Dosya**, **Uyku** (yeni `TvSettingsScreenKt$TvSettingsScreen$1$7` sınıfı + `ExternalSyntheticLambda0/1` + `Pam3ukSettingsSleepLambda`).
- Eski "Yayın Rehberi (EPG)" ayar bölümü (XMLTV adresi, hatırlatıcılar) aynen korundu.

**Üst başlık (saatin yanı)**
- Saatin solundaki 3. hızlı eylem ikonu `getSettingsRemote` → `getSettings`, etiketi "M3U / QR" → **"Ayarlar"**; tıklanınca `MainNavTab.SETTINGS` seçilir (lambda94 değişti).
- Radyo başlığındaki "Uyku" pill'i → **"Ayarlar"** pill'i (ikon `getSettings`), tıklanınca Ayarlar açılır (`ExternalSyntheticLambda900` + `pam3ukOpenSettings`).

**Oynatıcı seçenekleri**
- **Yayın Rehberi**: oynatma kapanır ve `MainNavTab.EPG_GUIDE` sekmesi açılır (`TvViewModel.openEpgGuideFromPlayer`, `Pam3ukBridge.openEpgGuide`, `Pam3ukEpgOptionLambda`).
- **Uyku**: `TvViewModel.cycleSleepTimer()` çağrılır (`Pam3ukBridge.cycleSleep`, `Pam3ukSleepOptionLambda`).
- Yeni statik köprü sınıfı: **`Pam3ukBridge`** (`viewModel` alanı Landing'e bağlanır: `LandingAndChannelScreensKt` içinde `sput-object v6, Pam3ukBridge->viewModel`).
- **Düzeltme:** ilk denemede eklenen blok "Oynatıcıdan çık" öğesinden sonra kalmıştı (liste sırası bozulacaktı); blok "Kanalı gizle" öğesinden önceye, `getClear()` öğesinin hemen öncesine taşındı.

**Hata giderme (derleme)**
- Enjeksiyon bloğunda `getgetCalendarMonth()` (çift get) hatası düzeltildi.
- `v68..v76` yüksek v register'ları için `const/4` → `const/16` kullanıldı; register aralığı aşıldığı için `invoke-virtual {v68}` → `invoke-virtual/range {v68 .. v68}` yapıldı.
- apktool 3 artımlı derleme önbelleği nedeniyle sürüm düşmesi: `apply_github.py` her derlemede `apktool_out/build` klasörünü siliyor.
- `_work/apktool_out_v001_backup` yedek klasörü yer açmak için silindi.

**Sürüm**
- `github_config.json`: `version_name` = 0.0.2, `version_code` = 2, `release_tag` = v0.0.2.
- APK: `Pam3ukStream-0.0.2.apk` (versionCode 2, versionName 0.0.2), imza doğrulandı.
- Bu sürümün smali yamaları: `_work/patch_menu.py`, `_work/add_epg_section.py`, `_work/add_player_options.py`, `_work/add_settings_sleep_radio.py`, `_work/rebuild_shortcuts.py`.

### v0.0.1 — 2026-12-23 (GitHub yayını tamamlandı)

- Kullanıcının verdiği `repo` kapsamlı klasik PAT ile `GET /user` doğrulandı → `DreamParkStorys` (0 public repo).
- `_work\publish_github.py` çalıştırıldı:
  - `DreamParkStorys/Pam3uk-Stream` oluşturuldu; `README.md`, `PROGRESS.md`, `LICENSE`, `.gitignore`, `.env.example`, `tools/encrypt.py` yüklendi; ardından `logo.png` eklendi.
  - `DreamParkStorys/Pam3uk-Stream-Data` oluşturuldu; `README.md`, `LICENSE`, `.gitignore`, `channel/channels.enc`, `channel/radios.enc` yüklendi.
  - `v0.0.1` release'i açıldı: https://github.com/DreamParkStorys/Pam3uk-Stream-Data/releases/tag/v0.0.1 → `Pam3ukStream-0.0.1.apk` (26,9 MB) eklendi (HTTP 201).
- Doğrulama:
  - Ham URL: `raw.githubusercontent.com/DreamParkStorys/Pam3uk-Stream-Data/main/channel/channels.enc` → **HTTP 200**, 97.422 karakter, `PAM3UK_ENC_V1:` öneki.
  - CDN yedek: `cdn.jsdelivr.net/gh/DreamParkStorys/Pam3uk-Stream-Data@main/channel/channels.enc` → **HTTP 200**, 97.422 karakter, `PAM3UK_ENC_V1:` öneki.
  - `radios.enc` ham URL → HTTP 200, 75.750 karakter.
  - `api.github.com/repos/DreamParkStorys/Pam3uk-Stream-Data/releases/latest` → `tag_name: v0.0.1`, asset `Pam3ukStream-0.0.1.apk` (26,9 MB).
- Yerel git: her iki depo `origin/main` ile senkronlandı (`git reset --hard origin/main`); `_private/` ve araç kopyası uzakta yok (0 eşleşme).
- **Güvenlik:** PAT hiçbir dosyaya yazılmadı; yayın bittikten sonra GitHub'dan iptal edilmesi önerilir.

### v0.0.1 — 2026-12-22 (başlangıç sürümü ve GitHub hesabı)

- Uygulamanın **başlangıç sürümü `0.0.1` (versionCode 1, release etiketi `v0.0.1`)** olarak sabitlendi; tüm ekran, hakkında, hata raporu ve güncelleme denetimi dizeleri `0.0.1` / `v0.0.1`.
- `_work\github_config.json`: `owner` = **DreamParkStorys**, `version_name` = `0.0.1`, `version_code` = `1`, `release_tag` = `v0.0.1`.
- `_work\apply_github.py`: sürüm değiştirme adımı genelleştirildi (önceki `2.5.x` / `0.0.x` dizeleri hedef sürüme çevrilir; Chrome user-agent içindeki `125.0.0.1` gibi dizeler etkilenmez).
- APK yeniden derlendi: **`Pam3ukStream-0.0.1.apk`**; `aapt2 dump badging` → `com.pam3uk.stream`, `versionName 0.0.1`, `versionCode 1`; APK içi URL'ler `DreamParkStorys/Pam3uk-Stream-Data` adresine bakar.
- README/PROGRESS sürüm ve depo sahibi bilgileri güncellendi.

### v0.0.1 — 2026-12-22 (güvenlik / uyum denetimi — doküman ve depo revizyonu)

**Denetim sonuçları (özet)**
- Çalışma dizini tarandı (987,8 MB, ~78.000 dosya). Gerçek erişim belirteci, parola veya özel anahtar bulunmadı; canlı token deseni eşleşmesi 0.
- Riskli bulgular: gizli anahtarın yerel dosyada düz metin olması, düz metin yayın listeleri, orijinal APK ve decompile çalışma alanı, `LICENSE`/`.gitignore` eksikliği, "IPTV" ve türev ifadeler.
- Kullanıcı kararları (9 madde) doğrultusunda aşağıdaki düzenlemeler uygulandı.

**Uygulanan düzenlemeler**
1. **Kök `.gitignore` eklendi:** `_work/`, orijinal APK + ham içeriği, `Pam3uk_Kaynaklar/`, `*.m3u`, `*.m3u8`, `_private/`, `.env`, `*.keystore`, `*.jks`, `*.apk`, `*.idsig`, `*.dex`, `*.log`, `__pycache__/`, `build/`, `dist/`.
2. **`LICENSE` (MIT) eklendi** — her iki depoda: `Copyright (c) 2026 Pam3uk Stream`.
3. **`.env.example` eklendi** — `GH_TOKEN=YOUR_GITHUB_PAT`, `PAM3UK_KEY=CHANGE_ME` (gerçek değer yok).
4. **Token yer tutucuları:** örnek belirteç metni → `YOUR_GITHUB_PAT` (README + yayınlama scripti).
5. **Anahtar maskeleme:** bu dosyada ve README'de eski uygulamaya ait anahtar/anlatım kaldırıldı; tersine mühendislik adımları kısaltıldı. Gizli anahtar yalnızca `_private\key.txt` ve APK içinde (tasarım gereği) bulunur.
6. **Doküman dili:** "IPTV" → "medya oynatıcı / M3U oynatıcı"; türev ifadesi kaldırıldı; veri deposu README'si ve `tools\encrypt.py` docstring'i nötrleştirildi ("paketlenmiş veri", "AES-256 ile kodlanmış").
7. **Kod deposu araçları:** `tools\encrypt.py` köke eklendi (nötr docstring, `PAM3UK_KEY` / `_private\key.txt`).
8. **İki depo yapısı:** `Pam3uk-Stream` (README, PROGRESS, LICENSE, .gitignore, .env.example, tools/encrypt.py) ve `Pam3uk-Stream-Data` (`channel/channels.enc`, `channel/radios.enc`, README, LICENSE, .gitignore). Her ikisinde `main` dalında ilk temiz commit atıldı; push yapılmadı.
9. **`_work\publish_github.py` güncellendi:** iki depoyu nötr İngilizce açıklamalarla oluşturur, dosyaları yükler, `Pam3uk-Stream-Data` içinde `v0.0.1` release'ini açar ve APK'yı ekler; release notu nötrdür.
10. **Geçici denetim scriptleri** (`_work\_audit_*.py`) silindi.

**Bilinçli kabul edilen riskler**
- Release'e APK eklenmesi kullanıcı tarafından onaylandı (nötr release notu; eski marka adı geçmez).
- Banner görselindeki slogan ifadesi değiştirilmedi (düşük risk).

**Git hijyeni**
- Kökte `.git` yoktu; iki ayrı yerel depo başlatıldı. Repolara yalnızca temiz dosyalar girdi; `git status` ve `git ls-files` ile doğrulandı.

### v0.0.1 — 2026-12-22 (kendi veri kaynağı + güncelleme deposu)

**A) Kaynak analizi**
- Taban APK apktool 3.0.3 ile açıldı, jadx 1.5.7 ile Java'ya çevrildi.
- Gömülü veri dosyaları: `assets/channels.enc`, `assets/radios.enc` (AES-256-CBC, SHA-256 anahtar; biçim ayrıntıları bu dokümanda bilinçli olarak özetlenmiştir).
- Dış kaynak adresi ve güncelleme deposu tespit edildi; sunucudaki dosya gömülü paketle aynı boyuttaydı.
- Çözülen veri: **133 TV kanalı / 417 akış**, **155 radyo / 227 akış**.

**B) Marka değişimi (Pam3uk)**
- Uygulama adı **`Pam3uk Stream`**; paket **`com.pam3uk.stream`**.
- 420 smali + resource/manifest dâhil 426 dosyada marka geçişleri (URL şeması `pam3ukstream://`, mDNS `_pam3ukstream._tcp`, tercih anahtarları `pam3uk_*`, yedek dosyası `pam3uk_tv_backup.txt`, hata raporu `pam3uk_crash_log.txt`, hakkında metni vb.).
- 332 dosya/klasör yeniden adlandırıldı (`Pam3ukLogoKt`, `pam3uk_mark` vb.).
- Hakkında metni: `Pam3uk Stream: güçlü, hızlı ve kişisel yayın merkezi...`.
- Logo yazı markası: `Pam3uk Stream`.

**C) Logo (`logo.png`) entegrasyonu**
- `_work\make_assets.py` ile: `pam3uk_mark.png` (512 px), `pam3uk_wordmark.png` (1470×312), `ic_tv_banner.png` (640×360), `tv_poster_fallback.png` (640×360), `ic_stat_pam3uk.png` (mdpi→xxxhdpi), `pam3uk_launcher_foreground.png` + `pam3uk_launcher_monochrome.png` (tüm yoğunluklar).
- Adaptive icon XML'leri güncellendi; eski vektör drawable'lar silindi; `public.xml` düzeltildi.
- Web arayüzü ve `WebLogoDataKt` base64 logosu 96 px `logo.png` ile değiştirildi.
- **Hata giderme:** apktool 3 artımlı derleme önbelleği (`apktool_out\build`) sürüm/manifest değişikliklerini yansıtmıyordu → derleme öncesi siliniyor.
- **Hata giderme:** silinen drawable'lar `public.xml`'de kalınca aapt2 hatası → public tablosu düzeltildi.

**D) Yerel M3U/JSON çıktıları** (`Pam3uk_Kaynaklar\`, git dışı)
- `Pam3uk_Stream_Tum_Kanallar.m3u` (288 kayıt), `Canli_TV.m3u` (133), `Canli_TV_tum_yayinlar.m3u` (417), `Radyo.m3u` (155), `Radyo_tum_yayinlar.m3u` (227), iki JSON.

**E) Kendi paketlenmiş veri kaynağı ve güncelleme deposu**
- `Pam3uk_Encrypted_Source\` oluşturuldu: `channel\channels.enc`, `channel\radios.enc`, `tools\encrypt.py`, `_private\key.txt`, `README.md`, `.gitignore`.
- Gömülü `assets/channels.enc` / `radios.enc` kendi anahtarımızla yeniden kodlandı (v2.2.0 TV, v2.3.0 radyo, 2026-12-22).
- APK'ya uygulananlar (`_work\apply_github.py`): anahtar sabiti ve önek; iki veri URL'si (raw + jsDelivr); önbellek dosyası `pam3uk_channels_cached.enc`; `BuildConfig.GITHUB_REPO`; `FeatureHub` güncelleme denetimi; tüm sürüm dizeleri `0.0.1`; `apktool.yml` 0.0.1 / 1.
- Doğrulama: `aapt2 dump badging` → `com.pam3uk.stream`, 0.0.1 / 1; APK içi veri dosyaları kendi anahtarımızla açıldı (133 / 155 kayıt).

**F) Hız / gecikme analizi (henüz yama yapılmadı)**
1. HLS canlı başlangıç gecikme hedefi tanımlı değil (`HlsMediaSource` live offset yok).
2. Kanal başına 2500 ms sabit yedek kaynağa geçiş beklemesi; bağlantı zaman aşımı 5000/6500 ms.
3. Her kanal geçişinde `stop()` + yeni medya kaynağı + `prepare()`.
4. `reloadAllChannelsAndEpg` uzak senkronizasyonu bekliyor (cache-first değil).
5. Kanal başına "son çalışan/en hızlı kaynak" öğrenilmiyor.
6. LoadControl tamponları: normal 10/28 sn; düşük RAM 4/12 sn.
7. `HttpSecurity` sertifika doğrulamasını kapatıyor (güvenlik notu).

### v0.0.1 — 2026-12-22 (ilk marka değişimi)
- İlk düzenlenmiş APK üretildi ve doğrulandı (paket `com.pam3uk.stream`, sürüm 0.0.1); ardından v0.0.1 ile değiştirildi ve APK silindi.

---

## 4. Bekleyen İşler (Sıradaki Adımlar)

1. **Kullanıcı GitHub hesabı açar** ve kullanıcı adını bildirir.
2. **PAT (classic, `repo` kapsamı)** sohbete yapıştırılır. Depo oluşturma yetkisi gerekir.
3. `_work\github_config.json` → `owner` kullanıcı adıyla güncellenir.
4. `python _work\apply_github.py` → URL'ler depoya bakar, **`Pam3ukStream-0.0.1.apk`** üretilir.
5. `$env:GH_TOKEN="..." ; python _work\publish_github.py` → `Pam3uk-Stream` + `Pam3uk-Stream-Data` repoları oluşturulur, dosyalar yüklenir, `v0.0.1` release + APK eklenir. (Yerel commit'ler `git push` ile de gönderilebilir.)
6. Ham URL testi: `https://raw.githubusercontent.com/<kullanici>/Pam3uk-Stream-Data/main/channel/channels.enc` → 200 ve `PAM3UK_ENC_V1:` ile başlıyor mu?
7. PAT GitHub'dan revoke edilir.
8. Sonraki hedefler (kullanıcı onayıyla): menü yapısı ve M3U liste ekleme/kullanımı revizyonu; hız yamaları (yedek kaynak bekleme süresi, tampon, HLS live offset, cache-first liste); otomatik indirme/kurulum istenirse.

**Not:** `github_config.json` içindeki `owner` değişince `apply_github.py` tüm URL'leri otomatik günceller.

---

## 5. Önemli Dosya ve Komut Özeti

| Amaç | Yol |
|---|---|
| Kaynak ağacı | `_work\apktool_out` (git dışı) |
| Yedek kaynak ağacı | `_work\apktool_base` (git dışı) |
| Çözülmüş yerel veriler | `_work\channels.json`, `_work\radios.json` (git dışı) |
| M3U üretimi | `python _work\make_m3u.py` |
| Logo görselleri | `python _work\make_assets.py` |
| GitHub/config uygula + derle | `python _work\apply_github.py` |
| GitHub'a yayınla | `$env:GH_TOKEN="..."; python _work\publish_github.py` |
| Paket kodla/çöz | `python tools\encrypt.py --in ... --out ...` / `--decrypt` |
| APK doğrulama | `aapt2 dump badging`, `apksigner verify --print-certs` |

---

## 6. Sıfırdan Yeniden Tasarım İçin Final Prompt

> Aşağıdaki prompt, bu projeyi sıfırdan (boş bir klasörden) aynı noktaya getirmek için kullanılabilir.

```
Proje: "Pam3uk Stream" — Android TV/telefon için bağımsız medya oynatıcı (canlı TV, radyo, M3U oynatma).
Klasör: D:\AI - PROJELERIM\PAMUK STREAM 2
Girdiler: bir taban APK (mevcut bir Android TV oynatıcı), logo.png (Pam3uk logosu), Python 3.12 + Crypto/PIL/requests.
Ortam: JDK C:\Android\jdk-17.0.20.1+1, build-tools 34.0.0, apktool C:\Android\tools\apktool.jar (3.0.3, framework C:\Android\tools\apktool-framework), jadx 1.5.7.

HEDEF 1 — Marka değişimi:
- Uygulama adı "Pam3uk Stream", paket com.pam3uk.stream, sürüm 0.0.1 (versionCode 1).
- Tüm eski marka geçişleri "Pam3uk/pam3uk" olsun (başlıklar, hata raporu, yedek dosya adı, tercih anahtarları, URL şeması pam3ukstream://, mDNS _pam3ukstream._tcp, tema adı, drawable adları dahil); dosya/klasör adları da yeniden adlandırılsın.
- logo.png: adaptive launcher icon (tüm yoğunluklar + monochrome), TV banner, poster fallback, uygulama içi amblem 512px + "PAM3UK STREAM" yazı markası (1470x312), bildirim küçük ikonu (beyaz siluet), web arayüzü base64 logosu.
- Sürüm görünen tüm metinler 0.0.1.
- APK apktool ile açılır (_work/apktool_out), düzenlenir, yeniden derlenir, zipalign + debug keystore ile imzalanır. Derleme öncesi apktool_out/build silinir.

HEDEF 2 — Veri çıkarımı (yalnızca yerel, git dışı):
- Taban APK'nın gömülü veri dosyalarını (assets/*.enc) ve uzak veri adresini tespit et; içeriği çöz; TV + radyo kayıtlarını Pam3uk_Kaynaklar/ altına M3U + JSON olarak yaz (git dışı).

HEDEF 3 — Kendi paketlenmiş veri sistemimiz:
- Biçim: PAM3UK_ENC_V1: + Base64(IV || AES-256-CBC/PKCS5), anahtar = SHA-256(gizli anahtar). Gizli anahtar _private/key.txt (git dışı).
- Pam3uk_Encrypted_Source/: channel/channels.enc, channel/radios.enc, README.md (nötr dil), LICENSE (MIT), .gitignore; tools/encrypt.py kod deposunda.
- Smali: veri servisi içindeki anahtar sabiti, önek ve iki URL (raw.githubusercontent.com/<kullanici>/Pam3uk-Stream-Data/main/channel/channels.enc ve yedek cdn.jsdelivr.net/gh/<kullanici>/Pam3uk-Stream-Data@main/channel/channels.enc), önbellek adı pam3uk_channels_cached.enc.
- Güncelleme denetimi: BuildConfig.GITHUB_REPO ve FeatureHub$checkForUpdates$1 <kullanici>/Pam3uk-Stream-Data; api.github.com/repos/<repo>/releases/latest.
- Gömülü assets/channels.enc + radios.enc kendi anahtarla yeniden kodlansın.
- _work/github_config.json (owner, repo=Pam3uk-Stream-Data, branch=main, version_name=0.0.1, version_code=254), _work/apply_github.py, _work/publish_github.py (iki depo: Pam3uk-Stream + Pam3uk-Stream-Data; dosyaları yükle; Data deposunda v0.0.1 release + APK; release notu nötr).

HEDEF 4 — Depo hijyeni ve güvenlik:
- Kök .gitignore: _work/, taban APK ve ham içeriği, Pam3uk_Kaynaklar/, *.m3u, *.m3u8, _private/, .env, *.keystore, *.jks, *.apk, *.idsig, *.dex, *.log, __pycache__/, build/, dist/.
- LICENSE (MIT, "Copyright (c) 2026 Pam3uk Stream") her iki depoda; .env.example (GH_TOKEN=YOUR_GITHUB_PAT, PAM3UK_KEY=CHANGE_ME).
- Dokümanlarda "IPTV", türev ifadesi, eski uygulamaya ait anahtar ve tersine mühendislik adımları bulunmaz; veri deposu README ve araç docstring'leri nötr ("paketlenmiş veri", "AES-256 ile kodlanmış").
- İki yerel git deposu (Pam3uk-Stream kökte, Pam3uk-Stream-Data Pam3uk_Encrypted_Source içinde), main dalı, ilk temiz commit; push yok.

HEDEF 5 — Doğrulama:
- aapt2 dump badging: paket com.pam3uk.stream, versionName 0.0.1, versionCode 1.
- APK içindeki assets/*.enc kendi anahtarla açılmalı; eski önek/anahtar/marka dizeleri APK'da bulunmamalı.
- git ls-files listesinde yalnızca temiz dosyalar olmalı.
- Cihaz/emülatör yoksa yalnızca statik doğrulama yap.

KURALLAR: Daima Türkçe iletişim. README.md ve PROGRESS.md her oturumda okunur, her değişiklikte tarih+sürüm ile güncellenir. README ve PROGRESS'i tarih+versiyonla güncelle.
```

---

## 7. Oturum Notları

- **2026-12-22:** `README.md` ve `PROGRESS.md` oluşturuldu; tüm çalışma kayıt altına alındı. GitHub hesabı/PAT bekleniyor.
- **2026-12-22:** Güvenlik/uyum denetimi yapıldı; kullanıcı kararları doğrultusunda 10 madde uygulandı; iki temiz yerel git deposu başlatıldı. Sıradaki adım: GitHub kullanıcı adı + PAT.
- **2026-12-22:** GitHub hesabı `DreamParkStorys` olarak belirlendi; başlangıç sürümü `0.0.1` (v0.0.1) yapıldı, `Pam3ukStream-0.0.1.apk` üretildi. Repoların oluşturulup push edilmesi için PAT bekleniyor.
- **2026-12-23:** PAT ile iki depo oluşturuldu ve yayınlandı; `v0.0.1` release'i + APK eklendi; ham URL ve CDN yedeği 200 döndürüyor. PAT'in iptal edilmesi kullanıcıya hatırlatıldı.
- **2026-12-23:** Menü revizyonu (v0.0.2) tamamlandı; `Pam3ukStream-0.0.2.apk` üretildi ve `v0.0.2` release'ine yüklendi.
- **2026-12-23:** Açılır/kapanır sol menü (v0.0.3) tamamlandı; `Pam3ukStream-0.0.3.apk` üretildi ve `v0.0.3` release'ine yüklendi.
- **2026-12-24:** v0.0.3 çökme nedeni (MenuToggle v15/VerifyError) giderildi; landing ekranı kaldırıldı; otomatik güncelleme indirme/kurulum eklendi → `Pam3ukStream-0.0.4.apk` yayınlandı.
- **2026-12-24:** v0.0.4 açılışta çökme raporu üzerine animasyonlu genişlik çağrısı kaldırıldı (statik 210dp/0dp), çökme tanı kaydı eklendi → `Pam3ukStream-0.0.5.apk` yayınlandı.
- **2026-12-24:** v0.0.5 kullanıcı testi olumlu (açıldı). Landing geri getirildi, menü varsayılan kapalı yapıldı, buton üçgeni kaldırıldı, ValueAnimator ile yumuşak kayma eklendi → `Pam3ukStream-0.0.6.apk` yayınlandı.
- **2026-12-24:** v0.0.7 — logolu açılış ekranı eklendi, karşılama ekranına açılır/kapanır menü + buton eklendi, buton kapalıyken ">" açıkken "<" olarak sadeleştirildi → `Pam3ukStream-0.0.7.apk` yayınlandı.
