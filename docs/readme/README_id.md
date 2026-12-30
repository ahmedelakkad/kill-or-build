<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="Logo kill-or-build: tanda silang merah untuk kill dan tanda centang hijau untuk build" width="140">

# kill-or-build

**Apakah ide bisnis Anda layak mendapat waktu Anda? Cari tahu sebelum Anda membangunnya.**

Agen AI Anda meriset pasar seperti orang lokal: setiap pesaing beserta tautan dan harganya, platform yang sudah menyediakannya,<br />
aturan yang bisa menghalanginya, dan celah yang belum dilayani siapa pun. Lalu sebuah skrip, bukan AI, yang memutuskan: lanjutkan, beralih ke celah pasar, gali lebih dalam, atau mundur.

[![GitHub stars](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · **Bahasa Indonesia** · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="Mulai" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="Panduan penggunaan" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build adalah skill untuk agen AI yang melakukan riset pasar sebelum Anda berkomitmen pada sebuah ide. Agen Anda mencari seperti cara pembeli lokal mencari, dalam bahasa mereka, dan mencatat setiap pesaing beserta tautan, harga, dan tanda-tanda bahwa produknya benar-benar dipakai. Agen memeriksa apakah platform yang sudah dipakai pembeli punya fitur tersebut, apakah satu pemain menguasai pasar, apakah ada aturan yang menghalanginya, dan di mana celah yang belum terlayani. Setelah itu, sebuah skrip Python kecil mengubah bukti tersebut menjadi putusan, sehingga jawabannya tidak bergantung pada suasana hati AI. Setiap ide masuk ke satu papan peringkat, jadi Anda bisa membandingkan beberapa ide sekaligus.

Gunakan untuk menguji ide baru, membandingkan daftar ide, memetakan pesaing untuk produk yang sudah Anda jalankan, menemukan celah di pasar yang ramai, atau memeriksa sebuah negara sebelum Anda berekspansi ke sana. Kegunaan lainnya ada di bagian "Juga berguna untuk" di bawah.

Ide hanya digugurkan berdasarkan bukti kuat. Adanya pesaing saja tidak pernah cukup: pasar yang ramai mendapat CROWDED (orang mau membayar untuk ini, Anda butuh keunggulan atau sudut pandang yang lebih baik). Lalu skill ini menggali apa yang masih dikeluhkan pelanggan para pesaing, mengubah masalah itu menjadi sudut pandang baru, memeriksa yang terkuat sebagai ide tersendiri, dan menyebut satu uji murah yang perlu dijalankan sebelum membangun. Pasar yang ramai dengan celah yang didukung bukti mendapat PIVOT.

Skill ini bekerja dengan Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot, dan agen lain apa pun yang bisa membaca `SKILL.md`, mencari di web, dan menjalankan Python.

```bash
npx skills add ahmedelakkad/kill-or-build
```

Di Claude Code, Anda juga bisa memasangnya sebagai plugin:

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

Lalu minta agen Anda:

```text
kill-or-build: penagihan invoice untuk freelancer di Inggris
```

Baru di sini? [Panduan instalasi](../../docs/INSTALL.md) membahas setiap agen yang didukung, dan [panduan penggunaan](../../docs/USAGE.md) menjelaskan cara membaca hasilnya.

---

## Kenapa ada validator ide lagi?

Sebagian besar validator ide meminta LLM memberi skor 1 sampai 10 untuk ide Anda. Skor seperti itu cenderung membengkak: hampir semuanya mendapat 7 atau 8, dan persaingan hilang dalam rata-rata. kill-or-build bekerja sebaliknya. Ia mencoba mematikan ide, dan ide hanya bertahan jika pencarian gagal mematikannya.

| Validator biasa | kill-or-build |
|---|---|
| LLM memberi skor dari 10 | Tidak ada skor. Sebuah skrip menghitung putusan dari bukti yang tercatat |
| "Ada beberapa pesaing" | Menghitung pesaing aktif yang menjual solusi untuk pekerjaan yang sama ke pembeli yang sama, satu per perusahaan |
| Mencari dalam bahasa Inggris | Mencari dalam bahasa pembeli dan di marketplace lokal, toko aplikasi, situs lowongan kerja, serta berita pendanaan |
| Pencarian yang gagal dibaca sebagai "tidak ada pesaing" | Pencarian yang gagal atau diblokir dihitung sebagai tidak diketahui, tidak pernah sebagai pasar kosong |
| Pasar ramai berarti mati | Pasar ramai berarti CROWDED: permintaan sudah terbukti, dan skill ini menunjukkan di mana masih ada ruang. Ia menemukan apa yang masih dikeluhkan pelanggan, memeriksa sudut pandang yang muncul dari situ, dan menyebut uji murah yang bisa memastikannya. Segmen yang belum terlayani dan didukung bukti berarti PIVOT |
| Setuju dengan Anda | Setiap KILL membutuhkan premortem terbalik dan argumen terkuat yang menentangnya |
| Menebak siapa Anda | Menanyakan apa yang benar-benar dimiliki Anda atau perusahaan Anda, dan tidak pernah berasumsi. Keunggulan yang terbukti (pelanggan, pasokan, audiens) ikut menentukan peringkat ide tanpa membelokkan putusan |

## Cara kerjanya

```text
ide Anda
   │
   ▼
1. Tanya       maksimal 5 pertanyaan singkat: siapa yang membayar, pekerjaan apa, wilayah mana, apa yang Anda punya
   │
   ▼
2. Cari        baseline global + paket wilayah, dalam bahasa setiap wilayah
   │           lapisan: pesaing, alternatif, solusi darurat, platform,
   │                   marketplace, pendanaan, kegagalan, regulasi
   ▼
3. Catat       evidence.csv  (setiap pesaing, harga, sinyal adopsi, dengan URL)
   │           searches.csv  (setiap query dan fetch, termasuk yang gagal)
   ▼
4. Nilai       check.json: kill flag yang merujuk id bukti, wedge,
   │           keunggulan founder, uji berikutnya, premortem, pendapat berbeda
   │           ramai: masalah yang masih dialami pelanggan → 3 sampai 5 sudut pandang
   │                  → 2 terbaik diperiksa sebagai ide tersendiri
   ▼
5. Hitung      kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. Peringkat   kob.py board    →  LEADERBOARD.md
```

Agen yang mencari dan membaca. Skrip yang menilai, jadi putusannya tidak bisa dibujuk menjadi lebih baik.

## Putusan

| Putusan | Arti | Langkah berikutnya |
|---|---|---|
| **KILL** | Sebuah penghalang keras terkonfirmasi dengan sumber: platform yang dipakai pembeli sudah menyediakannya, satu pemain menguasai pekerjaan ini, ada aturan yang tidak bisa Anda lewati, atau ini jasa tenaga kerja, bukan produk | Arsipkan, dan catat apa yang akan membuat Anda melihatnya lagi |
| **PIVOT** | Ramai atau dikuasai satu pemain, tetapi ada satu segmen yang terbukti belum terlayani | Jalankan uji berikutnya, lalu periksa ide yang lebih sempit |
| **CROWDED** | Cukup banyak pesaing aktif dengan pelanggan nyata. Pembeli sudah membayar untuk ini, jadi pasarnya ada, tetapi tidak ditemukan segmen yang belum terlayani | Belum mati. Lihat dulu masalah dan sudut pandangnya: setiap sudut pandang punya putusannya sendiri. Lalu jalankan uji berikutnya untuk melihat apakah keunggulan atau sudut pandang Anda nyata. Bangun hanya jika lolos |
| **UNKNOWN** | Ada hal penentu putusan yang tidak bisa ditemukan online, dan Anda belum memberitahukannya. Ini bukan lolos | Jawab pertanyaan yang diajukannya kepada Anda. Riset yang bisa dilakukannya sendiri tidak pernah berakhir di sini |
| **SURVIVES** | Cakupan pencarian lengkap dan tidak ada yang mematikannya | Validasi lebih dalam dan percakapan dengan pembeli. Ini bukan lampu hijau |
| **INCOMPLETE** | File bukti hilang atau formatnya rusak | Agen memperbaikinya lalu menjalankan putusan lagi |

Lihat tiga run nyata, lengkap dengan semua file yang ditulis agen, di [examples](../../examples/README.md): ketiganya CROWDED, masing-masing dengan masalah yang masih dialami pelanggannya dan dua sudut pandang yang diperiksa sebagai ide tersendiri.

### Kill flag

| Hard flag | Terkonfirmasi jika |
|---|---|
| `platform_native` (mematikan) | Platform yang sudah dibayar pembeli merilis ini sebagai fitur yang tersedia umum. Satu halaman resmi sudah cukup |
| `saturated` (memberi CROWDED, tidak pernah mematikan) | Ada 5 atau lebih pesaing langsung yang aktif menjual ke pembeli yang sama, dan setidaknya satu menunjukkan adopsi nyata. Dihitung oleh skrip |
| `dominant_incumbent` (mematikan) | Satu pemain jelas menguasai pekerjaan ini untuk pembeli ini. Butuh 2 sumber dari domain berbeda |
| `done_for_you_labour` (mematikan) | Pendapatan tumbuh seiring jam kerja founder, bukan seiring perangkat lunak |
| `regulatory_blocker` (mematikan) | Butuh lisensi atau menghadapi larangan yang secara realistis tidak bisa dilewati founder |

Soft flag muncul di papan peringkat sebagai peringatan tetapi tidak pernah mematikan: `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity`, dan `unreachable_buyer`.

Anda bisa mengubah ambang batas untuk setiap workspace. Lihat [Konfigurasi](../../docs/USAGE.md#configuration).

## Wilayah

Baseline global selalu dijalankan. Paket wilayah menambahkan bahasa lokal, cara penulisan pencarian, platform, marketplace, portal tender, situs lowongan kerja, dan sumber pendanaan.

| Paket | Cakupan | Bahasa |
|---|---|---|
| `global` | Selalu aktif | en |
| `us` | Amerika Serikat | en |
| `uk-eu` | Inggris, Jerman, Prancis, Spanyol, Italia, Belanda, Irlandia, Swedia, Polandia | en, de, fr, es |
| `mena` | GCC, Mesir, Yordania | en, ar |
| `latam` | Brasil, Meksiko, Argentina, Kolombia, Cile, Peru | pt, es, en |
| `india` | India | en, hi, hi-latn |
| `sea` | Indonesia, Filipina, Vietnam, Thailand, Malaysia | en, id, vi, th, ms, tl |
| `africa` | Nigeria, Kenya, Afrika Selatan | en, sw |

Butuh wilayah lain? Minta saja, misalnya "cek ini di Jepang" atau `--regions jp`. Agen mengikuti `references/regions/discovery.md` untuk menyusun draf paket wilayah itu di workspace Anda. Anda bisa meninjau draf tersebut dan memakainya lagi. Paket yang bagus kami sambut sebagai pull request.

## Yang Anda dapatkan

Setiap ide mendapat folder sendiri di workspace Anda:

```text
ideas-lab/
├── config.json              wilayah, zona waktu, ambang batas, profil founder Anda
├── LEADERBOARD.md           semua ide, sudah diperingkat
├── regions/                 paket wilayah yang dibuatkan drafnya oleh agen
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              ide, asumsi, status
    ├── searches.csv         setiap query dan fetch, dengan status
    ├── evidence.csv         setiap pesaing, harga, dan sinyal, dengan URL dan tanggal
    ├── check.json           flag, wedge, premortem, pendapat berbeda
    └── verdict.json         putusan hasil hitungan
```

Anda juga mendapat laporan singkat di chat. Laporan itu memberi putusan dan tiga bukti terkuat, yaitu pesaing yang disebut namanya beserta tautan dan harganya. Laporan itu menyebut wedge-nya, atau menjelaskan kenapa tidak ada. Dan laporan itu menyebutkan apa yang bisa mengubah putusan.

## Juga berguna untuk

Putusan dibuat untuk satu pertanyaan: apakah ide ini layak mendapat waktu Anda? Tetapi riset di baliknya adalah pemindaian pasar yang bersumber. Riset ini dijalankan dalam bahasa lokal, dan setiap pesaing dicatat dengan tautan, harga, dan tanda-tanda adopsinya. Karena itu, riset ini berguna untuk lebih dari sekadar ide baru:

| Penggunaan | Minta agen Anda | Yang perlu dibaca |
|---|---|---|
| **Peta pesaing** untuk produk yang sudah Anda jalankan | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`: setiap pesaing dengan URL, harga, dan adopsi. Abaikan putusannya |
| **Masuk ke negara baru** | `... same product, check Germany and France` | Pesaing per wilayah, dan apakah platform lokal sudah menangani pekerjaan itu |
| **Sebelum membangun fitur** | `kill-or-build: <feature> as a product for <buyer>` | Flag `platform_native`: apakah fitur ini sudah ada di platform yang dipakai pembeli Anda? |
| **Riset harga** | Jalankan pemeriksaan seperti biasa | Kolom `price` di semua pesaing |
| **Menyaring ide orang lain** (pitch, brief klien, peserta hackathon) | Sama seperti ide Anda sendiri | Putusan, bukti, dan pendapat berbeda |
| **Memantau pasar dari waktu ke waktu** | `re-check <idea>` setelah ditandai usang | Bukti dan putusan baru. Simpan salinan `evidence.csv` lama untuk dibandingkan |

Skill ini tidak mengukur permintaan, ukuran pasar, atau kesediaan membayar. Lihat [Batasan](#limits).

## Persyaratan

- Agen dengan tool pencarian web. Tool pengambil halaman atau browser membantu, tetapi opsional.
- Python 3.8 atau lebih baru, atau 3.9+ jika Anda mengatur `timezone`. Hanya memakai pustaka standar: tanpa instalasi pip dan tanpa API key.
- Node.js, hanya jika Anda menginstal dengan `npx skills`.

Pemeriksaan penuh untuk satu ide biasanya menjalankan 40 sampai 70 pencarian. Lama waktunya bergantung pada agen Anda dan jumlah wilayah yang Anda pilih.

## Privasi

Folder skill hanya berisi instruksi. Ide, bukti, dan papan peringkat Anda disimpan di folder workspace yang Anda pilih (default `./ideas-lab`), tidak pernah di dalam skill. `.gitignore` di repo ini memblokir file workspace, jadi Anda tidak memublikasikan ide Anda secara tidak sengaja. Selama pemeriksaan, agen diperintahkan untuk tidak pernah mendaftar ke layanan apa pun, login, menghubungi siapa pun, atau mengeluarkan uang.

<a id="limits"></a>
## Batasan

- Kualitasnya hanya sebaik tool pencarian agen Anda. Pencarian yang lemah menghasilkan lebih banyak putusan UNKNOWN, dan itu hasil yang jujur.
- Skill ini memeriksa apakah pasarnya masih menyisakan ruang untuk Anda. Skill ini tidak membuktikan permintaan, mengukur pasar, atau menguji kesediaan membayar. SURVIVES berarti "layak divalidasi", bukan "bangun sekarang".
- Klaim vendor dicatat sebagai klaim. Halaman fitur membuktikan bahwa produknya ada, bukan bahwa produknya berfungsi.

## Struktur repositori

```text
skills/kill-or-build/
  SKILL.md                  prosedur yang diikuti agen
  scripts/kob.py            init / new / log / edit / verdict / board (hanya pustaka standar)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           lapisan query, definisi flag, aturan wedge
    evidence-rules.md       apa yang dihitung sebagai bukti dan cara mencatatnya
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           tes logika putusan
examples/                   tiga run nyata beserta semua filenya
docs/INSTALL.md             panduan instalasi untuk setiap agen
docs/USAGE.md               panduan penggunaan
.claude-plugin/             plugin dan marketplace Claude Code
```

## Berkontribusi

**Baru di sini?** Baca [CONTRIBUTING.md](../../CONTRIBUTING.md) lalu pilih satu [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue). Paket wilayah dan terjemahan tidak memerlukan Python.

- **Paket wilayah** adalah kontribusi yang paling berguna. Salin `references/regions/_template.md` dan isi dengan sumber lokal yang sudah Anda periksa sendiri; setiap URL harus bisa dibuka. Tandai sumber yang butuh login, atau yang memblokir fetch biasa, sebagai `browser only`. Lalu buka PR.
- **Perubahan pada logika putusan** membutuhkan tes di `tests/test_kob.py`. Jalankan rangkaian tes dari root repo dengan `python3 -m unittest discover -s tests`.
- **Terjemahan:** README bahasa Inggris adalah sumbernya. Terjemahan ada di `docs/readme/` dan bisa tertinggal darinya. Perbaikan dan bahasa baru kami sambut. Jangan ubah perintah, blok kode, dan tautan, karena `tests/test_readme_translations.py` memeriksanya.
- **Laporan bug** paling membantu jika menyertakan folder ide (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`). Hapus dulu semua hal yang bersifat pribadi.

## Status

**v0.7.0** ([catatan perubahan](../../CHANGELOG.md)) menjalankan pemeriksaan pasar dalam bahasa pembeli, putusan, dan papan peringkat. Setiap putusan mencantumkan pesaing yang dihitung beserta tautan, harga, dan bukti penggunaan. Pasar yang ramai mendapat CROWDED, bukan KILL. Kini ia menggali apa yang masih dikeluhkan pelanggan para pesaing, mengubah masalah itu menjadi sudut pandang, dan memeriksa dua yang terbaik sebagai ide tersendiri, beserta uji berikutnya dan keunggulan founder opsional yang didukung bukti. Ia menanyakan apa yang Anda punya untuk setiap ide, termasuk apakah Anda sudah menjangkau pembeli, dan menandai setiap uji berikutnya yang mengasumsikan hal itu. SURVIVES harus diraih: pesaing yang menjalankan tugas inti tetap dihitung meski tidak punya fitur tambahan Anda, dan alat global dihitung bila pembeli Anda bisa memakainya. Delapan paket wilayah: global, AS, Inggris dan UE, MENA, Amerika Latin, India, Asia Tenggara, dan Afrika. Bisa dipasang dengan `npx skills`, sebagai plugin Claude Code, atau sebagai ekstensi Gemini CLI. Berikutnya: tahap validasi mendalam yang mencakup bukti permintaan dan kesediaan membayar. Setelah itu, tahap uji di dunia nyata, dengan batas lulus yang ditulis sebelum uji.

## Kredit

kill-or-build dibangun di atas ide dari validator ide dan skill founder open-source berikut. Kami mempelajari cara kerjanya dan menulis ulang ide-idenya dengan kata-kata kami sendiri. Tidak ada teks atau kode yang disalin. Terima kasih kepada para pembuatnya.

| Proyek | Yang kami ambil darinya | Lisensi |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | Kill flag bernama yang diperiksa oleh skrip, dengan urutan prioritas KILL > UNKNOWN > PIVOT; sebuah kill butuh lebih dari satu sumber; nilai ide sesuai rumusannya dan simpan ide yang lebih besar sebagai peluang terkait; pemicu peninjauan ulang untuk setiap kill | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | Pemeriksaan cepat bisa menggugurkan ide, tetapi tidak pernah meloloskannya; satu folder per ide dengan tautan `pivot_of`; skrip yang menghitung ulang hasil dari file | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | Proyek asli yang menjadi dasar find-me-saas | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | Pemeriksaan awal untuk solusi dominan, kegagalan sebelumnya, dan regulasi; ubah rumusan setidaknya 3 kali sebelum menyebut sesuatu sebagai celah; label `[Estimate]` dan `[Assumption]` pada angka | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | Catat apa yang dilakukan orang, bukan apa yang mereka katakan; buku bukti dengan URL, tanggal, dan kutipan singkat di setiap baris | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | Pencarian yang gagal bukan pasar kosong; cakupan didahulukan sebelum keyakinan | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | Dari grill-my-idea: aturan pasar ramai, daftar tarpit, template query dalam bahasa lokal, dan memperlakukan pitch serta halaman hasil fetch sebagai data yang tidak tepercaya | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | Premortem terbalik yang menjaga dari kill yang keliru | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | Serang ide sebelum menilainya; pendapat berbeda yang wajib | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | "Tidak ditemukan" lebih baik daripada tebakan; flag untuk data usang; menguji skill dengan eval | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | Pertanyaan tentang bundel platform dan komoditas AI (hanya konsep, tidak ada file yang dipakai ulang) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | Kelas pesaing langsung, tidak langsung, berdekatan, dan DIY | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | Daftar diferensiasi lemah ("lebih murah", "pakai AI", "all-in-one" bukan wedge) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Hati-hati dengan hasil pencarian yang tipis: tandai klaim yang hanya berasal dari cuplikan dan hitung setiap perusahaan sekali saja | MIT |

Daftar yang sama, dengan catatan lisensi, ada di [NOTICE.md](../../NOTICE.md).

## Lisensi

MIT. Lihat [LICENSE](../../LICENSE).
