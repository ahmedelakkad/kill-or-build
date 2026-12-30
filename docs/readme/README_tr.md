<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="kill-or-build logosu: kill için kırmızı çarpı, build için yeşil onay işareti" width="140">

# kill-or-build

**İş fikriniz zamanınıza değer mi? Geliştirmeden önce öğrenin.**

Yapay zeka ajanınız pazarı yerel biri gibi araştırır: bağlantısı ve fiyatıyla her rakip, bunu zaten yapan platformlar,<br />
önünü kesebilecek kurallar ve kimsenin karşılamadığı boşluklar. Ardından kararı yapay zeka değil, bir betik verir: devam edin, bir boşluğa yönelin, daha derine inin ya da vazgeçin.

[![GitHub yıldızları](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Testler](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![MIT lisansı](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Русский](README_ru.md) · **Türkçe** · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="Başlayın" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="Kullanım kılavuzu" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build, bir fikre bağlanmadan önce pazar araştırmasını yapan bir ajan becerisidir (skill). Ajanınız yerel alıcılar nasıl arıyorsa öyle, onların dillerinde arar ve her rakibi bağlantısı, fiyatı ve kullanıldığına dair işaretlerle kaydeder. Alıcının zaten kullandığı bir platformda bu özelliğin olup olmadığını, pazara tek bir oyuncunun hâkim olup olmadığını, kuralların buna engel olup olmadığını ve karşılanmamış boşlukların nerede olduğunu kontrol eder. Ardından küçük bir Python betiği bu kanıtları bir karara dönüştürür, böylece cevap yapay zekanın keyfine bağlı olmaz. Her fikir aynı sıralama tablosuna girer, böylece birkaç fikri aynı anda karşılaştırabilirsiniz.

Yeni bir fikri sınamak, bir fikir listesini karşılaştırmak, zaten yürüttüğünüz bir ürünün rakiplerini haritalamak, kalabalık bir pazarda boşluk bulmak ya da genişlemeden önce bir ülkeyi incelemek için kullanın. Diğer kullanım alanları aşağıda "Şunlar için de faydalı" bölümünde.

Fikirler yalnızca sağlam kanıtla elenir. Rakiplerin olması asla yeterli değildir: kalabalık bir pazar CROWDED alır (insanlar bunun için para ödüyor, sizin bir avantaja ya da daha iyi bir açıya ihtiyacınız var). Ardından rakiplerin müşterilerinin hâlâ neden şikâyet ettiğini araştırır, bu sorunları yeni açılara dönüştürür, en güçlü açıları başlı başına birer fikir olarak kontrol eder ve geliştirmeden önce yapılacak ucuz bir test önerir. Kanıtlanmış bir boşluğu olan kalabalık bir pazar ise PIVOT alır.

Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot ve bir `SKILL.md` dosyasını okuyabilen, web'de arama yapabilen ve Python çalıştırabilen diğer tüm ajanlarla çalışır.

```bash
npx skills add ahmedelakkad/kill-or-build
```

Claude Code'da eklenti olarak da kurabilirsiniz:

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

Ardından ajanınıza şunu sorun:

```text
kill-or-build: Birleşik Krallık'taki serbest çalışanlar için ödenmemiş fatura takibi
```

Yeni misiniz? [Kurulum kılavuzu](../../docs/INSTALL.md) desteklenen tüm ajanları kapsar, [kullanım kılavuzu](../../docs/USAGE.md) ise sonuçların nasıl okunacağını açıklar.

---

## Neden bir fikir doğrulayıcı daha?

Çoğu fikir doğrulayıcı, fikrinizi 10 üzerinden puanlaması için bir LLM'e başvurur. Bu puanlar şişer: Neredeyse her şey 7 ya da 8 çıkar ve rekabet ortalamanın içinde kaybolur. kill-or-build tersini yapar. Fikri öldürmeye çalışır ve fikir ancak arama onu öldüremezse hayatta kalır.

| Tipik doğrulayıcı | kill-or-build |
|---|---|
| Bir LLM 10 üzerinden puan verir | Puan yok. Kararı kaydedilen kanıtlardan bir betik hesaplar |
| "Bazı rakipler var" | Aynı işi aynı alıcıya satan aktif rakipleri, her şirketten bir tane olacak şekilde sayar |
| İngilizce arar | Alıcının dillerinde ve yerel pazar yerlerinde, uygulama mağazalarında, iş ilanı sitelerinde ve yatırım haberlerinde arar |
| Başarısız bir arama "rakip yok" diye okunur | Başarısız ya da engellenen bir arama bilinmiyor sayılır, asla boş pazar sayılmaz |
| Kalabalık demek ölü demek | Kalabalık demek CROWDED demektir: talep kanıtlanmıştır ve nerede yer olduğunu gösterir. Müşterilerin hâlâ neden şikâyet ettiğini bulur, bundan çıkan açıları kontrol eder ve meseleyi netleştirecek ucuz testi söyler. Hizmet almayan bir segment kanıtlanmışsa PIVOT demektir |
| Size hak verir | Her KILL için ters bir premortem ve ona karşı en güçlü argüman gerekir |
| Kim olduğunuzu tahmin eder | Sizin ya da şirketinizin gerçekte neye sahip olduğunu sorar ve asla varsaymaz. Kanıtlanmış bir avantaj (müşteriler, tedarik, kitle) fikrin sıralamasını etkiler, ama kararı değiştirmez |

## Nasıl çalışır

```text
fikriniz
   │
   ▼
1. Giriş       en fazla 5 kısa soru: kim ödüyor, hangi iş, hangi bölgeler, elinizde ne var
   │
   ▼
2. Arama       küresel temel + bölge paketleri, her bölgenin dillerinde
   │           katmanlar: rakipler, alternatifler, geçici çözümler, platformlar,
   │                      pazar yerleri, yatırım, başarısızlıklar, regülasyon
   ▼
3. Kayıt       evidence.csv  (her rakip, fiyat, benimsenme sinyali, URL ile)
   │           searches.csv  (her sorgu ve sayfa çekme, başarısızlar dahil)
   ▼
4. Yargı       check.json: kanıt kimliklerine atıf yapan kill bayrakları, giriş noktası,
   │           kurucu avantajı, sonraki test, premortem, karşı görüş
   │           kalabalıksa: müşterilerin hâlâ yaşadığı sorunlar → 3 ila 5 açı
   │                        → en iyi 2'si başlı başına fikir olarak kontrol edilir
   ▼
5. Hesap       kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. Sıralama    kob.py board    →  LEADERBOARD.md
```

Arama ve okuma işini ajan yapar. Yargılama işini betik yapar, bu yüzden karar ikna yoluyla şişirilemez.

## Kararlar

| Karar | Anlamı | Sonra ne yapılmalı |
|---|---|---|
| **KILL** | Kesin bir engel kaynaklarla doğrulandı: alıcının kullandığı bir platform bunu sunuyor, işi tek bir oyuncu sahipleniyor, aşamayacağınız bir kural var ya da bu bir ürün değil, emek | Arşivleyin ve sizi yeniden bakmaya neyin yönelteceğini not edin |
| **PIVOT** | Kalabalık ya da tek bir oyuncunun elinde, ama bir segmentin hizmet almadığı kanıtlandı | Sonraki testi yapın, ardından daha dar fikri kontrol edin |
| **CROWDED** | Gerçek müşterileri olan yeterince aktif rakip var. Alıcılar bunun için zaten ödüyor, yani bir pazar var, ama hizmet almayan bir segment bulunamadı | Ölü değil. Önce sorunlara ve açılara bakın: her açının kendi kararı vardır. Sonra avantajınızın ya da açınızın gerçek olup olmadığını görmek için sonraki testi yapın. Yalnızca geçerse geliştirin |
| **UNKNOWN** | Kararı belirleyen bir şey internette bulunamıyor ve henüz siz de söylemediniz. Bu bir geçiş değil | Size sorduğu soruları yanıtlayın. Kendi yapabileceği araştırma asla burada kalmaz |
| **SURVIVES** | Arama kapsamı tam ve hiçbir şey fikri öldürmedi | Daha derin doğrulama ve alıcılarla görüşmeler. Bu bir "başla" işareti değildir |
| **INCOMPLETE** | Kanıt dosyaları eksik ya da hatalı | Ajan bunları düzeltir ve kararı yeniden çalıştırır |

Ajanın yazdığı tüm dosyalarla birlikte üç gerçek çalıştırmayı [examples](../../examples/README.md) içinde görebilirsiniz: üçü de CROWDED; her biri müşterilerinin hâlâ yaşadığı sorunları ve başlı başına fikir olarak kontrol edilmiş iki açıyı içeriyor.

### Kill bayrakları

| Kesin bayrak | Ne zaman doğrulanır |
|---|---|
| `platform_native` (öldürür) | Alıcının zaten ödeme yaptığı bir platform bunu herkese açık bir özellik olarak sunuyor. Tek bir resmi sayfa yeterlidir |
| `saturated` (CROWDED verir, asla öldürmez) | 5 veya daha fazla aktif doğrudan rakip aynı alıcıya satış yapıyor ve en az biri gerçek benimsenme gösteriyor. Betik tarafından hesaplanır |
| `dominant_incumbent` (öldürür) | Bu alıcı için bu işe açıkça tek bir oyuncu hakim. Farklı alan adlarında 2 kaynak gerekir |
| `done_for_you_labour` (öldürür) | Gelir yazılımla değil, kurucunun çalışma saatleriyle ölçeklenir |
| `regulatory_blocker` (öldürür) | Lisans gerektiriyor ya da kurucunun gerçekçi olarak aşamayacağı bir yasakla karşı karşıya |

Yumuşak bayraklar sıralama tablosunda uyarı olarak görünür ama asla öldürmez: `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity` ve `unreachable_buyer`.

Eşikleri her çalışma alanı için değiştirebilirsiniz. Bkz. [Yapılandırma](../../docs/USAGE.md#configuration).

## Bölgeler

Küresel temel her zaman çalışır. Bölge paketleri yerel dilleri, arama ifadelerini, platformları, pazar yerlerini, ihale portallarını, iş ilanı sitelerini ve yatırım kaynaklarını ekler.

| Paket | Kapsam | Diller |
|---|---|---|
| `global` | Her zaman açık | en |
| `us` | Amerika Birleşik Devletleri | en |
| `uk-eu` | Birleşik Krallık, Almanya, Fransa, İspanya, İtalya, Hollanda, İrlanda, İsveç, Polonya | en, de, fr, es |
| `mena` | Körfez ülkeleri (GCC), Mısır, Ürdün | en, ar |
| `latam` | Brezilya, Meksika, Arjantin, Kolombiya, Şili, Peru | pt, es, en |
| `india` | Hindistan | en, hi, hi-latn |
| `sea` | Endonezya, Filipinler, Vietnam, Tayland, Malezya | en, id, vi, th, ms, tl |
| `africa` | Nijerya, Kenya, Güney Afrika | en, sw |

Başka bir bölge mi gerekiyor? Sadece isteyin, örneğin "bunu Japonya'da kontrol et" ya da `--regions jp`. Ajan, o bölge için çalışma alanınızda bir paket taslağı hazırlamak üzere `references/regions/discovery.md` dosyasını izler. Taslağı gözden geçirip yeniden kullanabilirsiniz. İyi paketler pull request olarak memnuniyetle karşılanır.

## Neler elde edersiniz

Her fikir, çalışma alanınızda kendi klasörünü alır:

```text
ideas-lab/
├── config.json              bölgeleriniz, saat diliminiz, eşikler, kurucu profili
├── LEADERBOARD.md           sıralanmış tüm fikirler
├── regions/                 ajanın sizin için hazırladığı bölge paketleri
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              fikir, varsayımlar, durum
    ├── searches.csv         her sorgu ve sayfa çekme, durumuyla birlikte
    ├── evidence.csv         her rakip, fiyat ve sinyal, URL ve tarihle birlikte
    ├── check.json           bayraklar, giriş noktası, premortem, karşı görüş
    └── verdict.json         hesaplanan karar
```

Sohbette kısa bir rapor da alırsınız. Rapor kararı ve en güçlü üç kanıtı verir; bunlar bağlantıları ve fiyatlarıyla adı geçen rakiplerdir. Giriş noktasını belirtir ya da neden olmadığını söyler. Ve kararı neyin değiştireceğini söyler.

## Şunlar için de faydalı

Karar tek bir soru için tasarlandı: Bu fikir zamanınıza değer mi? Ama altındaki araştırma, kaynakları belirtilmiş bir pazar taramasıdır. Yerel dillerde yapılır ve her rakip bir bağlantı, bir fiyat ve benimsenme işaretleriyle kaydedilir. Bu da onu yeni fikirlerin ötesinde de kullanışlı kılar:

| Kullanım | Ajanınıza sorun | Neye bakmalı |
|---|---|---|
| Zaten yürüttüğünüz bir ürün için **rakip haritası** | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`: URL, fiyat ve benimsenme bilgisiyle her rakip. Kararı görmezden gelin |
| **Yeni bir ülkeye girmek** | `... same product, check Germany and France` | Bölge başına rakipler ve yerel bir platformun bu işi zaten karşılayıp karşılamadığı |
| **Bir özelliği geliştirmeden önce** | `kill-or-build: <feature> as a product for <buyer>` | `platform_native` bayrağı: Bu, alıcılarınızın kullandığı bir platformda zaten yerleşik mi? |
| **Fiyat araştırması** | Kontrolü normal şekilde çalıştırın | Rakipler genelinde `price` sütunu |
| **Başka birinin fikrini taramak** (bir sunum, bir müşteri brifi, bir hackathon projesi) | Kendi fikrinizle aynı şekilde | Karar, kanıtlar ve karşı görüş |
| **Bir pazarı zaman içinde izlemek** | Eskimiş olarak işaretlendiğinde `re-check <idea>` | Güncel kanıtlar ve karar. Karşılaştırmak için eski `evidence.csv` dosyasının bir kopyasını saklayın |

Talebi, pazar büyüklüğünü ya da ödeme isteğini ölçmez. Bkz. [Sınırlar](#limits).

## Gereksinimler

- Web arama aracı olan bir ajan. Sayfa çekme aracı ya da tarayıcı işe yarar ama isteğe bağlıdır.
- Python 3.8 veya üzeri; bir `timezone` ayarlarsanız 3.9+. Yalnızca standart kütüphaneyi kullanır: pip kurulumu ve API anahtarı gerekmez.
- Node.js, yalnızca `npx skills` ile kuruyorsanız.

Bir fikir için tam bir kontrol genellikle 40 ila 70 arama yapar. Bunun ne kadar süreceği ajanınıza ve kaç bölge seçtiğinize bağlıdır.

## Gizlilik

Beceri klasörü yalnızca talimatları barındırır. Fikirleriniz, kanıtlarınız ve sıralama tablonuz seçtiğiniz bir çalışma alanı klasöründe (varsayılan `./ideas-lab`) durur, asla becerinin içinde değil. Deponun `.gitignore` dosyası çalışma alanı dosyalarını engeller, böylece fikirlerinizi yanlışlıkla yayımlamazsınız. Kontrol sırasında ajana hiçbir yere kaydolmaması, oturum açmaması, kimseyle iletişime geçmemesi ve para harcamaması söylenir.

<a id="limits"></a>
## Sınırlar

- Ancak ajanınızın arama aracı kadar iyidir. Zayıf arama daha fazla UNKNOWN kararı verir ve dürüst sonuç da budur.
- Pazarın size yer bırakıp bırakmadığını kontrol eder. Talebi kanıtlamaz, pazar büyüklüğünü ölçmez ve ödeme isteğini test etmez. SURVIVES "doğrulamaya değer" demektir, "geliştirin" değil.
- Satıcı iddiaları iddia olarak kaydedilir. Bir özellik sayfası bir ürünün var olduğunu kanıtlar, çalıştığını değil.

## Depo yapısı

```text
skills/kill-or-build/
  SKILL.md                  ajanın izlediği prosedür
  scripts/kob.py            init / new / log / edit / verdict / board (yalnızca standart kütüphane)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           sorgu katmanları, bayrak tanımları, giriş noktası kuralları
    evidence-rules.md       neyin kanıt sayıldığı ve nasıl kaydedileceği
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           karar mantığı testleri
examples/                   tüm dosyalarıyla üç gerçek çalıştırma
docs/INSTALL.md             her ajan için kurulum kılavuzu
docs/USAGE.md               kullanım kılavuzu
.claude-plugin/             Claude Code eklentisi ve pazar yeri
```

## Katkıda bulunma

**Yeni misiniz?** [CONTRIBUTING.md](../../CONTRIBUTING.md) dosyasını okuyun ve bir [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue) seçin. Bölge paketleri ve çeviriler için Python bilmeniz gerekmez.

- **Bölge paketleri** en faydalı katkıdır. `references/regions/_template.md` dosyasını kopyalayın ve kendiniz kontrol ettiğiniz yerel kaynaklarla doldurun; her URL açılmalıdır. Oturum açma gerektiren ya da düz sayfa çekmeyi engelleyen kaynakları `browser only` olarak işaretleyin. Ardından bir PR açın.
- **Karar mantığındaki değişiklikler** `tests/test_kob.py` içinde bir test gerektirir. Test paketini depo kökünden `python3 -m unittest discover -s tests` ile çalıştırın.
- **Çeviriler:** Kaynak İngilizce README'dir. Çeviriler `docs/readme/` içinde bulunur ve ondan geride kalabilir. Düzeltmeler ve yeni diller memnuniyetle karşılanır. Komutları, kod bloklarını ve bağlantıları değiştirmeyin, çünkü `tests/test_readme_translations.py` bunları kontrol eder.
- **Hata raporları** fikir klasörünü (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`) içerdiğinde en çok işe yarar. Önce özel olan her şeyi kaldırın.

## Durum

**v0.7.0** ([değişiklik günlüğü](../../CHANGELOG.md)), alıcının dillerinde pazar kontrolünü, kararı ve sıralama tablosunu yapar. Her karar, sayılan rakipleri bağlantı, fiyat ve kullanım kanıtıyla listeler. Kalabalık bir pazar KILL değil, CROWDED alır. Artık rakiplerin müşterilerinin hâlâ neden şikâyet ettiğini araştırır, bu sorunları açılara dönüştürür ve en iyi ikisini başlı başına birer fikir olarak kontrol eder; yanında bir sonraki test ile isteğe bağlı, kanıtlı bir kurucu avantajı gelir. Her fikir için, alıcıya zaten ulaşıp ulaşmadığınız da dahil olmak üzere neye sahip olduğunuzu sorar ve bunu varsayan her sonraki testi işaretler. SURVIVES hak edilerek alınır: temel işi yapan rakipler sizin ek özelliğiniz olmasa da sayılır, küresel araçlar da alıcılarınız kullanabiliyorsa sayılır. Sekiz bölge paketi: global, ABD, Birleşik Krallık ve AB, MENA, Latin Amerika, Hindistan, Güneydoğu Asya ve Afrika. `npx skills` ile, Claude Code eklentisi ya da Gemini CLI uzantısı olarak kurulur. Sırada, talep kanıtını ve ödeme isteğini kapsayan bir derin doğrulama aşaması var. Ardından, başarı ölçütleri testten önce yazılan gerçek dünya test aşaması gelecek.

## Teşekkürler

kill-or-build, bu açık kaynaklı fikir doğrulayıcılarından ve kurucu becerilerinden gelen fikirler üzerine kuruludur. Nasıl çalıştıklarını inceledik ve fikirleri kendi sözlerimizle yeniden yazdık. Hiçbir metin ya da kod kopyalanmadı. Yazarlarına teşekkür ederiz.

| Proje | Ondan ne aldık | Lisans |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | Bir betiğin kontrol ettiği adlandırılmış kill bayrakları, KILL > UNKNOWN > PIVOT önceliğiyle; bir kill için birden fazla kaynak gerekir; fikri belirtildiği haliyle puanlamak ve daha büyük fikirleri komşu fırsatlar olarak kenara ayırmak; her kill için bir yeniden inceleme tetikleyicisi | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | Hızlı bir kontrol bir fikri eleyebilir ama asla onaylayamaz; `pivot_of` bağlantılarıyla fikir başına bir klasör; sonuçları dosyalardan yeniden hesaplayan bir betik | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | find-me-saas'ın üzerine kurulduğu orijinal proje | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | Baskın bir çözüm, emsal bir başarısızlık ve regülasyon için ön kontroller; bir şeye boşluk demeden önce en az 3 kez yeniden ifade etmek; sayılarda `[Estimate]` ve `[Assumption]` etiketleri | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | İnsanların ne söylediğini değil, ne yaptığını kaydetmek; her satır için bir URL, bir tarih ve kısa bir alıntı içeren kanıt defteri | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | Başarısız bir arama boş bir pazar demek değildir; kapsam güvenden önce gelir | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | grill-my-idea'dan: kalabalık pazar kuralı, tarpit listesi, yerel dilde sorgu şablonları ve sunumlarla çekilen sayfaları güvenilmeyen veri olarak ele almak | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | Yanlış elemelere karşı koruyan ters premortem | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | Fikri yargılamadan önce ona saldırmak; zorunlu bir karşı görüş | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | "Bulunamadı" bir tahminden iyidir; eskimiş veriler için bayraklar; bir beceriyi eval'larla test etmek | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | Platform paketi ve yapay zekanın metalaşması soruları (yalnızca kavramlar, hiçbir dosya yeniden kullanılmadı) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | Doğrudan, dolaylı, komşu ve kendin yap (DIY) rakip sınıfları | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | Zayıf farklılaşma listesi ("daha ucuz", "yapay zeka kullanıyor", "hepsi bir arada" giriş noktası değildir) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Zayıf arama sonuçlarında dikkat: yalnızca snippet'e dayanan iddiaları işaretlemek ve her şirketi bir kez saymak | MIT |

Aynı liste, lisans notlarıyla birlikte [NOTICE.md](../../NOTICE.md) dosyasında yer alır.

## Lisans

MIT. Bkz. [LICENSE](../../LICENSE).
