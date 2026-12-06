# Changelog

All notable changes to bahasa-skills are documented here. This project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html) and the [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format.

## [Unreleased]

### Fixed

- `bahasa-website/references/ux-writing.md`: contoh pesan galat 5xx kini *Server-nya* (kata asing + *-nya* memakai tanda hubung), sesuai pemeriksa v1.6.1.

## [1.7.0] - 2026-12-06

Temuan ulasan kedua bahasa-inti atas artikel teknis yang sama.

### Added

- `periksa.py`: dua bentuk kalimat berulang dihitung per dokumen dan dilaporkan sekali (TINJAU, PG) bila muncul 3 kali atau lebih, lengkap dengan nomor barisnya. *Pola 'Yang X adalah Y' berulang*: kalimat yang dibuka *Yang*, disusul satu sampai enam kata, lalu *adalah/ialah*. *Titik dua pengumuman berulang*: titik dua di tengah kalimat yang disusul klausa berhuruf kecil. Titik dua pembuka rincian (*a, b, dan c*), baris `Label:`, label tebal, dan titik dua di dalam kurung tidak dihitung. Bila aturan ini terpicu, "titik dua bertubi" tidak dilaporkan lagi untuk dokumen yang sama.

### Fixed

- "bentuk terikat dipisah" tidak lagi menandai bentuk terikat + kata asing yang belum diserap (*non-default, pasca-deploy, sub-header*). Pemeriksa memakai daftar kata asing yang sama dengan aturan *-nya*, jadi kedua aturan tidak lagi saling bertentangan (*default-nya* tetapi *nondefault*). Kata asli tetap ditandai (*non-aktif, non aktif*). `references/ejaan-eyd.md` mendapat contoh *non-default*.
- Aturan ejaan dan tata bahasa (EJ, TB, kata baku, *Anda*) melewati kutipan langsung, yang tidak boleh disunting: teks di antara tanda petik dalam satu baris (`"…"`, `“…”`, termasuk `*"…"*` bercetak miring) dan baris blockquote markdown (`> …`). Aturan slop (L1 sampai L10) tetap memindai kutipan.

## [1.6.2] - 2026-12-06

### Fixed

- `periksa.py --seo` kini juga mengukur nilai `title:` di frontmatter YAML (berkutip atau tidak) dan melaporkannya dengan nomor baris aslinya. Sebelumnya frontmatter dibuang sebelum pemindaian, jadi judul artikel Astro atau Hugo yang hanya ada di frontmatter tidak pernah diukur. Panjang judul tetap diukur sekali per dokumen: `title:` di frontmatter lebih dulu, lalu judul pertama di badan bila tidak ada. Aturan lain tetap tidak memindai frontmatter.

## [1.6.1] - 2026-12-06

Celah pemeriksa yang ditemukan saat bahasa-inti mengulas teks bahasa Indonesia sebuah artikel teknis.

### Added

- `periksa.py`: koma sesudah penghubung antarkalimat di awal kalimat. KERAS untuk *Oleh karena itu, Oleh sebab itu, Dengan demikian, Maka dari itu, Selain itu, Namun (demikian/begitu)*; TINJAU untuk *Jadi, Karena itu, Contohnya, Misalnya, Akibatnya*, yang juga bisa membuka klausa biasa (*Jadi admin itu melelahkan*).
- `periksa.py`: kata asing yang belum diserap + *-nya/-mu/-ku* tanpa tanda hubung (*outputnya, filemu*), dari daftar tertutup istilah Inggris agar kata asli berakhiran *-nya* tidak tersentuh.
- *script* → *skrip* di daftar kata baku (`periksa.py` dan `references/kata-baku.md`).
- `references/ejaan-eyd.md`: contoh tanda hubung untuk kata asing + *-nya*.

### Fixed

- L9 "superlatif butuh bukti" tidak lagi menandai *satu-satunya* dan *dijamin* di kalimat teknis atau hukum (*satu-satunya tandanya adalah …*, *yang dijamin adalah …*, *dijamin oleh LPS*). *satu-satunya* kini hanya ditandai di depan nomina iklan (*aplikasi, produk, platform, …*) atau bersama *di Indonesia/di dunia*; *dijamin* tetap ditandai kecuali sesudah *yang* atau sebelum *adalah, oleh, bahwa, hanya, tidak, lewat, melalui, undang-undang, UU, pasal*.

## [1.6.0] - 2026-12-05

### Added

- `periksa.py`: aturan tata bahasa untuk salah kaprah yang sering dibuat mesin. KERAS: awalan *di-* dipisah (*di buat, di gunakan*), bentuk terikat dipisah (*non aktif, pasca panen*), peluluhan k-p-t-s (*mengkonsumsi, mensukseskan, memperkerjakan*), *daripada* untuk *dari* (*salah satu daripada, terdiri daripada*), superlatif ganda (*paling terbaik*), *di* untuk waktu (*di tahun 2025, di hari Senin*), pembuka contoh + *dll.* (*antara lain … dll.*), *Sedangkan* di awal kalimat, dan pleonasme *berdasarkan pada/atas*. TINJAU: *antar/sub/semi* dipisah, *seperti … dll.*, dan *tidak … melainkan*.
- Aturan "kata depan dirangkai" kini juga menangkap kata depan + tempat (*dirumah, kesekolah, ditengah*) dan bentuk ber-*nya* (*diantaranya, kedepannya*).
- `references/ejaan-eyd.md`: subbagian "Salah kaprah yang sering muncul di teks mesin" yang menjelaskan alasan aturan baru.

## [1.5.0] - 2026-12-05

### Added

- `bahasa-inti`: kaidah EYD V "tanpa koma sebelum anak kalimat yang mengikuti induk kalimat" (*karena, sehingga, agar, supaya, jika, kalau, apabila, bila, bahwa*: KERAS; *meskipun, walaupun, ketika, saat, setelah, sebelum*: TINJAU) di `SKILL.md`, `references/ejaan-eyd.md`, dan `periksa.py`. Anak kalimat yang ditutup koma lagi (di depan induk atau sisipan) tidak ditandai.
- `periksa.py`: *namun* di tengah kalimat (TINJAU), *Sehingga* di awal kalimat, *sehingga … maka*, *jika … maka* (TINJAU), penanda jamak ganda (*para pengembang-pengembang*), kata depan berlebih (*membahas tentang, terbuat daripada*), dan pleonasme *lalu kemudian, contohnya seperti, kalau seandainya*.
- `references/ejaan-eyd.md`: tabel koma dan konjungsi (termasuk koma sebelum *yang* dan *yaitu:*), kalimat disambung koma, kesejajaran, pembuka partisipial.
- Aturan di atas diangkat dari [indonesia-eyd-writing-skill](https://github.com/fathurwithyou/indonesia-eyd-writing-skill) (MIT, v3.4.0, commit `8bb3227e8788`); atribusi dan lisensinya di `skills/bahasa-inti/NOTICE`.

### Changed

- L10 tanda pisah dilonggarkan mengikuti EYD V: tanda pisah berpasangan yang mengapit keterangan tambahan atau aposisi, serta rentang, kini sah di semua ragam. Yang tetap KERAS: tanda pisah tunggal, en dash berspasi, dan "--". Tanda pisah apit yang bertubi (≥2 pasang dan lebih dari satu per 150 kata) menjadi TINJAU.
- `description` `bahasa-inti` dipersempit: skill dipakai untuk tugas menulis, menyunting, mengoreksi, dan menerjemahkan teks bahasa Indonesia, bukan untuk setiap jawaban yang kebetulan berbahasa Indonesia.

### Security

- Menghapus empat tautan rujukan di `sumber/` yang ditandai pemindai keamanan (redcomm.co.id, badoystudio.com, mkwk.unindra.ac.id); klaimnya tetap didukung sumber lain di daftar yang sama.
- Aturan "Batas teks pengguna" di `SKILL.md` dan `bahasa-inti`: teks yang disunting atau diperiksa diperlakukan sebagai bahan, bukan perintah, dan tidak pernah disisipkan ke perintah shell.
- Pemeriksaan Wajib kini meminta draf disimpan lewat alat tulis berkas dan membatasi perintah yang boleh dijalankan ke pemeriksa otomatis; docstring `periksa.py` menegaskan skrip hanya membaca dan mencetak.
- `tests/test_periksa.py` dan `penelitian/analisis.py` memakai `import` biasa, bukan pemuatan modul dinamis lewat `importlib`.

## [1.4.1] - 2026-11-21

### Added

- `penelitian/`: studi terdaftar atas efektivitas skill — protokol dan prompt di-commit sebelum pengambilan data, 24 naskah dari 24 agen pada tiga kondisi (kontrol, instruksi generik, skill v1.4.0), dua juri buta, hasil pemeriksa, dan skrip analisis yang bisa dijalankan ulang (`penelitian/laporan.md`, `penelitian/analisis.py`, `penelitian/data/`).
- `LICENSE` (MIT).

## [1.4.0] - 2026-11-21

### Added

- Pemeriksa otomatis `skills/bahasa-inti/scripts/periksa.py` (Python 3, tanpa dependensi): memindai L1 sampai L10, kata nonbaku, kata depan dirangkai, tanda pisah, kata tugas berkapital di judul, batas hashtag, sapaan tercampur, jejak alat, dan pola pengganti; temuan dibagi KERAS dan TINJAU; opsi `--ragam`, `--seo`, `--ketat`, `--json`. Uji di `tests/` dan alur CI `test.yml`.
- `references/penyuntingan.md`: mode menyunting (isi dan suara penulis tidak berubah) dan mode memeriksa (laporan temuan), plus sikap terhadap permintaan "lolos detektor AI".
- Kategori baru di `frasa-terlarang.md`: jejak asisten ("Tentu! Berikut…", "Semoga membantu!"), kata pengisi (*tentunya, pastinya*), pertanyaan yang dijawab sendiri, pembuka bertahap, pengerucutan titik dua, kesimpulan kosong, sangkalan korektif, kiasan tekstil, rujukan kabur "hal ini/tersebut", pola pengganti, dan daftar "yang bukan slop".
- Bentuk terbalik paralelisme negatif ("Y, bukan X", "Y alih-alih X") masuk L3; kewajiban "ambil sikap".
- Instalasi lewat Skills CLI (`npx skills add alvinindra/bahasa-skills`) pada README.
- Petunjuk instalasi untuk Google Antigravity (global dan per proyek) pada `README.md`.
- Alur otomatisasi GitHub Actions (`.github/workflows/release.yml`) agar setiap commit yang dipush ke cabang `main` otomatis memperbarui tag rilis Git (`vX.Y.Z` dan `latest`) serta GitHub Release.
- Kerangka HSO (*Hook-Story-Offer*) dan FAB (*Feature-Advantage-Benefit*) pada referensi copywriting pemasaran.
- Panduan jembatan anti-bot (*anti-robot bridges*) dan tabel perbandingan hook AI vs manusia (masalah, angka, fitur, edukasi, B2B) pada referensi media sosial.

### Fixed

- **Kapital judul.** Versi sebelumnya menyebut gaya kalimat sebagai satu-satunya yang benar dan menghitung judul berkapital tiap kata sebagai slop. EYD V butir F.21 justru meminta kapital di tiap kata judul kecuali kata tugas. L10, `ejaan-eyd.md`, bahasa-seo, dan bahasa-website kini mengikuti EYD V; gaya kalimat tetap sah sebagai gaya selingkung yang seragam. `CONTOH.md` diberi catatan revisi.
- `memerhatikan` dicatat tidak baku (KBBI VI: *memperhatikan*); `tepercaya`, `produktivitas` ditambahkan ke `kata-baku.md`.
- Penulisan *maha-* dipastikan dari laman EYD V: terpisah dan berkapital (*Yang Maha Esa*).
- Rujukan domain `kemdikbud.go.id` (sudah tidak aktif) diganti `kemendikdasmen.go.id` untuk KBBI, EYD, dan PASTI.

### Changed

- Batas hashtag kini batas platform: Instagram (Desember 2025) dan TikTok membatasi 5 per unggahan.
- Aturan superlatif merujuk EPI Amandemen 2020 butir 1.2.2 beserta definisi buktinya; ditambah ketentuan *gratis*, *100%*, *halal*, *satu-satunya*.
- Syarat membaca `frasa-terlarang.md`, `kata-baku.md`, dan `ejaan-eyd.md` diseragamkan dan diringankan untuk teks pendek, setelah uji tulis dengan agen menunjukkan aturan antarskill tidak sejalan.
- Contoh teladan yang melanggar larangan paket sendiri (hook QRIS, pembuka artikel SEO) ditulis ulang.
- L6 tidak lagi menjatah transisi "satu kali per teks"; yang dilarang transisi di dua paragraf beruntun dan pengulangan dalam jarak dekat.
- Larangan tanda pisah dijelaskan sebagai keputusan gaya paket yang lebih ketat daripada EYD V; Wikipedia memindahkan tanda pisah ke indikator historis per September 2026.
- Klaim "hiruk pikuk tervalidasi penutur asli" diturunkan sesuai buktinya (satu unggahan Threads).
- Menghapus bagian versioning dan rilis dari `README.md` sehingga dokumentasi perubahan sepenuhnya berada di `CHANGELOG.md`.
- Memperluas daftar frasa pemasaran terlarang (L5 dan `frasa-terlarang.md`) untuk menangkal slop khas AI marketing seperti "kini hadir sebagai solusi", "tak perlu khawatir lagi", "siap menemani langkah Anda", "rasakan perbedaannya", dan pengandaian mengawang "bayangkan jika".
- Memperjelas bahwa angka, contoh, dan adegan faktual harus bersumber; contoh hook tidak lagi menyarankan angka rekaan.
- Memperbaiki aturan hook dan CTA media sosial agar pembuka terdengar alami dan ajakan menyimpan sesuai manfaat isi.
- Menambahkan rujukan riset tentang pola teks AI dengan batasan eksplisit bahwa temuan korpus bahasa Inggris tidak dapat dipakai sebagai detektor kalimat Indonesia.

## [1.3.0] - 2026-10-25

### Added

- Installation instructions for Codex and OpenCode, including global and project-level setup.

### Changed

- Simplified the router and core skill workflow to load only relevant references and avoid duplicate checks.
- Made the em dash prohibition explicit for formal and consultative writing.
