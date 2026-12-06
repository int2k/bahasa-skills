"""Uji pemeriksa slop. Jalankan: python3 -m unittest discover -s tests"""

import pathlib
import re
import sys
import unittest

AKAR = pathlib.Path(__file__).resolve().parent.parent
INTI = AKAR / "skills" / "bahasa-inti"
sys.path.insert(0, str(INTI / "scripts"))
import periksa  # noqa: E402


def kode(teks, ragam=None, tingkat=None):
    temuan, _ = periksa.periksa(teks, ragam)
    return [t["kode"] for t in temuan if tingkat is None or t["tingkat"] == tingkat]


def nama(teks, ragam=None):
    return [t["nama"] for t in periksa.periksa(teks, ragam)[0]]


class LaranganKeras(unittest.TestCase):
    def test_pembuka_klise(self):
        self.assertIn("L1", kode("Di era digital yang serba cepat ini, bisnis berubah."))
        self.assertIn("L1", kode("Seiring perkembangan teknologi, cara belanja ikut berubah."))
        self.assertIn("L1", kode("Tak bisa dimungkiri, harga naik."))

    def test_penutup_ritual(self):
        self.assertIn("L2", kode("Semoga bermanfaat!"))
        self.assertIn("L2", kode("Jadi, tunggu apa lagi?"))

    def test_paralelisme_negatif(self):
        self.assertIn("L3", kode("Aplikasi ini bukan hanya cepat, tetapi juga hemat baterai."))
        self.assertIn("L3", kode("Caption bukan sekadar teks, ia sarana membangkitkan emosi."))
        self.assertIn("L3", kode("Digitalisasi bukan lagi pilihan, melainkan keharusan."))

    def test_tripel_kata_sifat(self):
        self.assertIn("L4", kode("Layanan kami cepat, mudah, dan terjangkau."))
        self.assertNotIn("L4", kode("Kamu butuh domain, hosting, dan CMS."))

    def test_kosakata_slop(self):
        for teks in ("Di tengah hiruk pikuk kota.", "Ini sangat krusial.", "Mari menyelami topiknya.",
                     "Kini hadir Kasirin untuk UMKM.", "Bawa bisnismu ke level berikutnya."):
            self.assertIn("L5", kode(teks), teks)
        self.assertNotIn("L5", kode("Lanskap Bromo berubah setelah erupsi."))

    def test_transisi_beruntun(self):
        teks = "Selain itu, biayanya turun.\n\nOleh karena itu, kami pindah.\n"
        self.assertIn("L6", kode(teks))
        self.assertNotIn("L6", kode("Biayanya turun.\n\nOleh karena itu, kami pindah.\n"))

    def test_meta_dan_pengisi(self):
        self.assertIn("L7", kode("Artikel ini akan membahas cara menabung."))
        self.assertIn("L7", kode("Penting untuk dicatat bahwa harga berubah."))

    def test_atribusi_kabur(self):
        self.assertIn("L8", kode("Para ahli menilai tren ini berlanjut."))
        self.assertNotIn("L8", kode("Kobak dkk. (2025) menemukan 379 kata berlebih."))

    def test_jejak_asisten(self):
        self.assertIn("L9", kode("Tentu! Berikut caption untuk produk Anda."))
        self.assertIn("L9", kode("Semoga membantu."))
        self.assertIn("L9", kode("Pertanyaan yang sangat bagus."))

    def test_superlatif_hanya_tinjau(self):
        self.assertIn("L9", kode("Sabun terlaris di kategori ini.", tingkat="TINJAU"))
        self.assertNotIn("L9", kode("Sabun terlaris di kategori ini.", tingkat="KERAS"))
        for iklan in ("Satu-satunya aplikasi kasir yang kamu butuhkan.", "Hasil dijamin puas.",
                      "Krim ini dijamin 100% ampuh.", "Dijamin putih dalam 7 hari.",
                      "Satu-satunya kopi lokal di Indonesia yang begini."):
            self.assertIn("superlatif butuh bukti", nama(iklan), iklan)
        # kalimat teknis dari ulasan PR 76 duakilonet-web
        for teknis in ("Satu-satunya tandanya adalah warning di log.", "Yang dijamin adalah bentuknya.",
                       "Ini satu-satunya perintah yang dijalankan.", "Simpanan dijamin oleh LPS.",
                       "Hasil yang dijamin hanya format JSON."):
            self.assertNotIn("superlatif butuh bukti", nama(teknis), teknis)


class Format(unittest.TestCase):
    def test_tanda_pisah_sah_menurut_eyd(self):
        for ragam in (None, "resmi"):
            self.assertNotIn("L10", kode("Toko ini—yang baru buka—ramai.", ragam))
            self.assertNotIn("L10", kode("Gerakan itu—amanat Sumpah Pemuda—terus digelorakan.", ragam))
            self.assertNotIn("L10", kode("Periode 2019—2022 dicatat.", ragam))

    def test_tanda_pisah_gaya(self):
        self.assertIn("L10", kode("Toko ini ramai—dan itu penting.", tingkat="KERAS"))
        self.assertIn("L10", kode("Hasilnya – seperti dugaan – naik.", tingkat="KERAS"))
        self.assertIn("L10", kode("Toko ini—yang baru buka. Ramai—sekali.", tingkat="KERAS"))
        bertubi = "Toko—baru—ramai. Kopi—enak—murah. Parkir—luas—gratis.\n"
        self.assertIn("tanda pisah bertubi", nama(bertubi))
        self.assertNotIn("L10", kode(bertubi, tingkat="KERAS"))

    def test_judul_eyd(self):
        self.assertIn("kata tugas berhuruf kapital di judul", nama("# Dampak Teknologi Dan Digitalisasi"))
        self.assertEqual([], kode("# Cara Mengatur Keuangan Rumah Tangga dengan Gaji UMR"))
        self.assertEqual([], kode("# Cara mengatur keuangan rumah tangga"))
        self.assertEqual([], kode("Judul: Dari Ave Maria ke Jalan Lain ke Roma"))
        teks = "Cara Mengatur Keuangan Rumah Tangga: 50/30/20 Untuk Gaji UMR\n\nRumus ini membagi gaji jadi tiga pos.\n"
        self.assertIn("kata tugas berhuruf kapital di judul", nama(teks))
        self.assertEqual(2, nama("# 5 Tips Memilih Laptop Untuk Mahasiswa Yang Tepat").count(
            "kata tugas berhuruf kapital di judul"))
        self.assertEqual([], kode("Kasirin sekarang bisa terima QRIS\n\nBiayanya gratis sampai Oktober.\n"))
        self.assertEqual([], kode("Ia Pergi Ke Pasar.\n"))

    def test_panjang_judul_seo(self):
        panjang = "# Cara Mengatur Keuangan Rumah Tangga dengan Gaji UMR Pakai Rumus 50/30/20\n"
        self.assertIn("judul lebih dari 60 karakter", [t["nama"] for t in periksa.periksa(panjang, seo=True)[0]])
        self.assertNotIn("judul lebih dari 60 karakter", nama(panjang))

    def test_panjang_judul_frontmatter_seo(self):
        def panjang_seo(teks, seo=True):
            return [t for t in periksa.periksa(teks, seo=seo)[0] if t["nama"] == "judul lebih dari 60 karakter"]
        judul = "Cara Mengatur Keuangan Rumah Tangga dengan Gaji UMR Pakai Rumus 50/30/20 Tiap Bulan"
        badan = "Rumus ini membagi gaji jadi tiga pos.\n"
        teks = f"---\nlayout: post\ntitle: {judul}\n---\n\n{badan}"
        temuan = panjang_seo(teks)
        self.assertEqual(1, len(temuan))
        self.assertEqual(3, temuan[0]["baris"])
        self.assertEqual(f"{len(judul)} karakter", temuan[0]["kutipan"])
        self.assertEqual([], panjang_seo(teks, seo=False))
        for kutip in ('"', "'"):
            self.assertEqual(1, len(panjang_seo(f"---\ntitle: {kutip}{judul}{kutip}\n---\n{badan}")))
        pas = "x" * 60
        self.assertEqual([], panjang_seo(f"---\ntitle: \"{pas}\"\n---\n{badan}"))
        self.assertEqual([], panjang_seo(f"---\ntitle: {pas}  # catatan\n---\n{badan}"))
        # judul frontmatter diukur lebih dulu; H1 panjang di badan tidak diukur lagi
        self.assertEqual([], panjang_seo(f"---\ntitle: Pendek\n---\n\n# {judul}\n\n{badan}"))
        # kunci bersarang bukan judul; tanpa title: kembali ke judul badan
        self.assertEqual(1, len(panjang_seo(f"---\nseo:\n  title: Pendek\n---\n\n# {judul}\n\n{badan}")))
        self.assertEqual(1, len(panjang_seo(f"# {judul}\n\n{badan}")))

    def test_hashtag(self):
        self.assertIn("hashtag berlebih", nama("Promo. #a1 #b2 #c3 #d4 #e5 #f6"))
        self.assertNotIn("hashtag berlebih", nama("Promo. #a1 #b2 #c3 #d4 #e5"))
        self.assertIn("hashtag generik", nama("Promo. #fyp"))

    def test_jejak_alat_dan_templat(self):
        self.assertIn("jejak alat", nama("Harga naik. :contentReference[oaicite:1]{index=1}"))
        self.assertIn("templat belum diisi", nama("Halo [Nama Pelanggan], pesananmu dikirim."))
        self.assertEqual([], kode("Angka ini belum dicek. [RUJUKAN DIPERLUKAN: data BI 2025]"))

    def test_frontmatter_dan_kode_dilewati(self):
        teks = "---\nname: x\ndescription: Di era digital ini\n---\n\n```\nsemoga bermanfaat\n```\nIsi `resiko` bersih.\n"
        self.assertEqual([], kode(teks))


class EjaanDanTataBahasa(unittest.TestCase):
    def test_kata_baku(self):
        for salah in ("silahkan", "resiko", "mempraktekkan", "menganalisa", "beresiko", "merubah",
                      "mempengaruhi", "memerhatikan", "terpercaya", "dimana", "kerjasama", "ketrampilan",
                      "dipersilahkan", "merespon", "berhutang", "elit", "script", "scriptnya"):
            self.assertIn("EJ", kode(f"Kata {salah} muncul."), salah)

    def test_bukan_salah_eja(self):
        for benar in ("Seekor rubah lewat.", "Silakan masuk.", "Ia memperhatikan detail.",
                      "Risiko kecil.", "Kami bekerja sama.", "Layanan tepercaya.",
                      "Penelitian ini melibatkan 40 responden.", "Sistemnya responsif dan kompleks.",
                      "Ia bernapas lega.", "Pemahaman peserta naik.", "Skrip CI jalan.",
                      "Aplikasinya ditulis dengan JavaScript."):
            self.assertNotIn("EJ", kode(benar), benar)

    def test_anda_kapital(self):
        self.assertIn("Anda tanpa kapital", nama("Silakan cek email anda."))
        self.assertNotIn("Anda tanpa kapital", nama("Silakan cek email Anda."))

    def test_penghubung_dan_pleonasme(self):
        self.assertIn("TB", kode("Sistem yang mana harus diganti."))
        self.assertIn("TB", kode("Ini adalah merupakan masalah."))
        self.assertIn("TB", kode("Meskipun hujan, tetapi ia datang."))

    def test_koma_anak_kalimat(self):
        for salah in ("Mereka terlambat, sehingga tidak dapat mengikuti acara.",
                      "Ikuti langkah ini, karena salah konfigurasi berdampak besar.",
                      "Simpan kuitansinya, supaya kamu tidak bolak-balik.",
                      "Ia mengatakan, bahwa harga naik.", "Saya akan datang, kalau diundang."):
            self.assertIn("koma sebelum anak kalimat", nama(salah), salah)
            self.assertIn("TB", kode(salah, tingkat="KERAS"), salah)
        for benar in ("Mereka terlambat sehingga tidak dapat mengikuti acara.",
                      "Kalau diundang, saya akan datang.", "Namun, karena hujan, acara batal.",
                      "Data ini, jika valid, dipakai.", "Harga naik, karena itu kami pindah.",
                      "Ia membawa buku, majalah, dan koran.", "Saya ingin pergi, tetapi hujan."):
            self.assertNotIn("koma sebelum anak kalimat", nama(benar), benar)
        self.assertIn("TB", kode("Ia datang, meskipun hujan.", tingkat="TINJAU"))
        self.assertNotIn("TB", kode("Ia datang, meskipun hujan.", tingkat="KERAS"))

    def test_koma_sesudah_penghubung(self):
        aturan = "tanpa koma sesudah penghubung antarkalimat"
        def tingkat(teks):
            return [t["tingkat"] for t in periksa.periksa(teks)[0] if t["nama"] == aturan]
        for salah in ("Oleh karena itu kami pindah.", "Harga naik. Namun pembeli tetap datang.",
                      "Selain itu biaya turun.", "- Dengan demikian tim hemat.",
                      "Stok habis. Namun demikian toko buka."):
            self.assertEqual(["KERAS"], tingkat(salah), salah)
        # kalimat dari ulasan PR 76: Jadi/Karena itu/Contohnya bisa membuka klausa biasa, jadi TINJAU
        for ragu in ("Jadi aplikasi LangChain kamu tidak kena 400.",
                     "Karena itu lebih baik kamu yang memilih waktunya.",
                     "Contohnya pipeline evaluasi di Claude Sonnet 4.6 gagal.", "Akibatnya fatal."):
            self.assertEqual(["TINJAU"], tingkat(ragu), ragu)
        for benar in ("Jadi, aplikasi kamu aman.", "Oleh karena itu, kami pindah.", "Namun, pembeli datang.",
                      "Namun demikian, toko buka.", "Harga naik, karena itu kami pindah.",
                      "Ia ingin jadi dokter.", "## Jadi Apa Artinya", "Jadi?", "Contohnya: kopi dan teh.",
                      "Jadilah pembeli cerdas.", "Data dari `Jadi foo` dibuang."):
            self.assertEqual([], tingkat(benar), benar)

    def test_kata_asing_berakhiran(self):
        aturan = "kata asing + -nya tanpa tanda hubung"
        for salah in ("Lihat outputnya di log.", "Filemu sudah terunggah.", "Requestnya ditolak.",
                      "Lupa passwordnya?"):
            self.assertIn(aturan, nama(salah), salah)
        for benar in ("Lihat output-nya di log.", "Lihat keluarannya.", "Ia hanya bertanya.",
                      "Semua punya file sendiri.", "Error-nya muncul.",
                      "Cek `outputnya` di terminal."):
            self.assertNotIn(aturan, nama(benar), benar)

    def test_konjungsi_dan_kata_depan_dari_eyd(self):
        self.assertIn("namun di tengah kalimat", nama("Tim bekerja keras, namun hasilnya kurang."))
        self.assertIn("sehingga di awal kalimat", nama("Hujan deras. Sehingga acara batal."))
        self.assertNotIn("sehingga di awal kalimat", nama("Hujan deras sehingga acara batal."))
        self.assertIn("jika ... maka", nama("Jika model gagal, maka tim mengganti parameter."))
        self.assertIn("konjungsi ganda", nama("Stok habis sehingga pesanan ditunda, maka pelanggan dihubungi."))
        self.assertIn("pleonasme", nama("Docker penting bagi para developer-developer."))
        self.assertIn("pleonasme", nama("Klik simpan, lalu kemudian tutup."))
        self.assertNotIn("pleonasme", nama("Para pengembang memakai kata-kata baku."))
        self.assertIn("kata depan berlebih", nama("Kita membahas tentang Docker."))
        self.assertNotIn("kata depan berlebih", nama("Kita membahas Docker."))

    def test_bentuk_terikat_kata_asing(self):
        aturan = "bentuk terikat dipisah"
        for salah in ("Akun non-aktif dihapus.", "Akun non aktif dihapus.", "Nilai non default dipakai.",
                      "Masa pasca-panen tiba.", "Bus antar-kota berangkat."):
            self.assertIn(aturan, nama(salah), salah)
        for benar in ("Ia memakai nilai non-default untuk sampling.", "Rapat pasca-deploy dimulai.",
                      "Fitur multi-browser siap.", "Ada sub-header baru."):
            self.assertNotIn(aturan, nama(benar), benar)

    def test_kutipan_langsung_dilewati(self):
        aturan = "bentuk terikat dipisah"
        for kutipan in ('Dokumen menulis *"relies on a non aktif value"* di sana.',
                        'Ia berkata, "akun non aktif dihapus," lalu pergi.',
                        "Ia berkata, “akun non aktif dihapus,” lalu pergi.",
                        "> Akun non aktif dihapus.", "> Silahkan masuk, anda dipersilakan."):
            self.assertEqual([], kode(kutipan, tingkat="KERAS"), kutipan)
        temuan = periksa.periksa('Kata "non aktif" ditulis non aktif di sini.')[0]
        self.assertEqual([(aturan, 26)], [(t["nama"], t["kolom"]) for t in temuan if t["nama"] == aturan])
        self.assertIn("kata tidak baku", nama("Silahkan masuk."))

    def test_pola_kalimat_berulang(self):
        teks = ("Yang baru datang bersama 2.0.0 adalah versi API-nya.\n\nIni pembuka. Yang berbeda adalah "
                "header-nya.\n\n## Yang dijamin ialah bentuknya\n")
        temuan = [t for t in periksa.periksa(teks)[0] if t["nama"] == "pola 'Yang X adalah Y' berulang"]
        self.assertEqual([("TINJAU", "3 kali, baris 1, 3, 5")], [(t["tingkat"], t["kutipan"]) for t in temuan])
        for kurang in ("Yang baru adalah versi.\n\nYang lama adalah tipe.\n",
                       "Barang yang dijual adalah kopi. Toko yang buka adalah toko A. Data yang hilang adalah log.",
                       "Yang baru, katanya, adalah versi. Yang lama. Ini adalah tipe. Yang dijamin hanya bentuk.",
                       '"Yang baru adalah versi." "Yang lama adalah tipe." "Yang dijamin adalah bentuk."'):
            self.assertNotIn("pola 'Yang X adalah Y' berulang", nama(kurang), kurang)

    def test_titik_dua_pengumuman_berulang(self):
        aturan = "titik dua pengumuman berulang"
        teks = ("Error yang paling mudah ditangani: error-nya langsung muncul di log.\n\n"
                "Di sisimu tidak: agent tetap jalan tanpa tanda.\n\n"
                "Kamu kembali ke masalah tadi: tertinggal di API lama tanpa sadar.\n")
        temuan = [t for t in periksa.periksa(teks)[0] if t["nama"] == aturan]
        self.assertEqual([("TINJAU", "3 kali, baris 1, 3, 5")], [(t["tingkat"], t["kutipan"]) for t in temuan])
        self.assertNotIn("titik dua bertubi", nama(teks))
        bukan = ("Ada tiga parameter yang dihapus: temperature, top_p, dan top_k.\n"
                 "Catatan: contoh ini hanya potongan.\n"
                 "**Penulis tamu kami:** tim riset internal.\n"
                 "Kami menjual tiga produk utama:\n- kopi\n- teh\n"
                 "Contoh dari dokumen (catatan: hanya prinsip) tersedia.\n"
                 'Ia menulis, "hasilnya jelas sekali: semua gagal total."\n'
                 "## Bagian yang paling penting: hasil uji\n"
                 "Rumus yang bekerja di sini: hasil → pembatas.\n")
        self.assertNotIn(aturan, nama(bukan))

    def test_kesalahan_tata_bahasa_mesin(self):
        # (nama aturan, tingkat, contoh salah, contoh benar yang mirip)
        kasus = [
            ("kata depan dirangkai", "KERAS", "Ia bekerja dirumah.", "Ia bekerja di rumah."),
            ("kata depan dirangkai", "KERAS", "Diantaranya ada tiga.", "Di antaranya ada tiga."),
            ("kata depan dirangkai", "KERAS", "Rencana kedepannya jelas.", "Pesanan didesak masuk."),
            ("awalan di- dipisah", "KERAS", "Laporan di buat tim.", "Laporan dibuat tim."),
            ("awalan di- dipisah", "KERAS", "Data di gunakan ulang.", "Toko di kanan jalan."),
            ("awalan di- dipisah", "KERAS", "Fitur di sukai pengguna.", "Kami tinggal di Tarakan."),
            ("bentuk terikat dipisah", "KERAS", "Akun non aktif dihapus.", "Warga non-Indonesia hadir."),
            ("bentuk terikat dipisah", "KERAS", "Masa pasca panen tiba.", "Masa pascapanen tiba."),
            ("bentuk terikat dipisah", "TINJAU", "Bus antar kota berangkat.", "Bus antarkota berangkat."),
            ("peluluhan k-p-t-s", "KERAS", "Kami mengkonsumsi gula.", "Tim mengkaji data mentah."),
            ("peluluhan k-p-t-s", "KERAS", "Ayo mensukseskan acara.", "Kesehatan mental penting."),
            ("peluluhan k-p-t-s", "KERAS", "Kami memperkerjakan 20 orang.", "Kami mempunyai menteri baru."),
            ("pleonasme", "KERAS", "Berdasarkan pada data BPS.", "Berdasarkan data BPS."),
            ("daripada untuk dari", "KERAS", "Ini salah satu daripada fitur kami.",
             "Biayanya lebih murah daripada tahun lalu."),
            ("daripada untuk dari", "KERAS", "Tim terdiri daripada lima orang.", "Tim terdiri atas lima orang."),
            ("superlatif ganda", "KERAS", "Ini pilihan paling terbaik.", "Ini kota paling terkenal."),
            ("di untuk waktu", "KERAS", "Harga naik di tahun 2025.", "Harga naik pada tahun 2025."),
            ("di untuk waktu", "KERAS", "Kami buka di hari Senin.", "Kami buka di toko pusat."),
            ("contoh lalu dan lain-lain", "KERAS", "Kami jual, antara lain, roti, kue, dll.",
             "Kami jual roti, kue, dll."),
            ("contoh lalu dan lain-lain", "TINJAU", "Ada camilan seperti keripik, kacang, dan sebagainya.",
             "Ada camilan seperti keripik dan kacang."),
            ("tidak ... melainkan", "TINJAU", "Ia tidak pergi, melainkan tidur.", "Ia bukan pergi, melainkan tidur."),
            ("sedangkan di awal kalimat", "KERAS", "Toko A buka. Sedangkan toko B tutup.",
             "Toko A buka, sedangkan toko B tutup."),
        ]
        for aturan, tingkat, salah, benar in kasus:
            temuan = periksa.periksa(salah)[0]
            self.assertIn((aturan, tingkat), [(t["nama"], t["tingkat"]) for t in temuan], salah)
            self.assertNotIn(aturan, nama(benar), benar)

    def test_sapaan_tercampur(self):
        self.assertIn("sapaan tercampur", nama("Tingkatkan bisnis Anda. Kamu bisa mulai gratis."))
        self.assertNotIn("sapaan tercampur", nama('Pembeli bertanya, "Anda buka?" Kamu jawab: buka.'))

    def test_ragam_formal(self):
        self.assertIn("KS", kode("Hasilnya nggak signifikan.", ragam="resmi"))
        self.assertNotIn("KS", kode("Hasilnya nggak signifikan.", ragam="santai"))


class Sinkron(unittest.TestCase):
    def test_teks_bersih(self):
        teks = ("Ada pembeli di warungmu pegang HP. \"Bisa bayar QRIS?\" Kamu jawab apa?\n\n"
                "Kasirin sekarang terima pembayaran QRIS dari aplikasi yang biasa kamu pakai.\n\n"
                "Buka aplikasi Kasirin, lalu aktifkan QRIS di menu pembayaran.\n\n#kasirin #qriswarung\n")
        self.assertEqual([], kode(teks, tingkat="KERAS"))

    def test_daftar_nonbaku_ada_di_referensi(self):
        rujukan = (INTI / "references" / "kata-baku.md").read_text(encoding="utf-8").lower()
        hilang = [k for k in list(periksa.NONBAKU) + list(periksa.NONBAKU_UTUH)
                  if not re.search(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", rujukan)]
        self.assertEqual([], hilang, "kata di periksa.py belum tercantum di kata-baku.md")

    def test_kode_keluar(self):
        import contextlib, io, tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as f:
            f.write("Semoga bermanfaat!\n")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, periksa.main([f.name]))
            self.assertEqual(1, periksa.main(["--ketat", f.name]))
        pathlib.Path(f.name).unlink()

if __name__ == "__main__":
    unittest.main()
