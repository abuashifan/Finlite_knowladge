# Aturan pajak yang dipakai

Dikumpulkan 2026-12-29, dicocokkan dengan naskah resmi 2026-12-30. **Bukan nasihat pajak.** Kolom "Kepastian":

- **Teks**: dibaca dari naskah peraturannya, dan pasalnya belum diubah menurut `reference/peraturan/pasal.csv`.
- **Artikel**: dari media atau situs pajak, belum dicocokkan ke naskah.
- **Periksa**: belum ada sumber yang cukup, wajib dipastikan sebelum fasenya dikerjakan.

Naskahnya di [`reference/peraturan/`](../../reference/peraturan/README.md). Sebelum mengutip pasal, cek statusnya di
`pasal.csv`: pasal yang sudah dihapus masih terbaca di naskah lama. "UU KUP", "UU PPh", dan "UU PPN" dibaca dari naskah
gabungan [Mei 2023](../../reference/peraturan/naskah/uu/sdsn-perpajakan-2023.md).

## Faktur pajak PKP

| Aturan | Isi | Kepastian |
|---|---|---|
| Uang muka | Faktur pajak dibuat saat pembayaran diterima, walau barang belum dikirim (UU PPN Pasal 13 ayat 1a huruf b) | Teks |
| Terlambat atau tidak membuat faktur | Denda 1% dari DPP, di luar PPN yang tetap wajib disetor (UU KUP Pasal 14 ayat 4) | Teks |
| Satu faktur untuk sebulan | Boleh satu faktur pajak untuk semua penyerahan ke pembeli yang sama dalam satu bulan, dibuat paling lama akhir bulan itu (UU PPN Pasal 13 ayat 2-2a) | Teks |
| Retur | Mengurangi pajak keluaran penjual saat barang dikembalikan, lewat nota retur elektronik yang dibuat pembeli pada saat itu juga. Nota yang tidak dibuat, tidak lengkap, terlambat, atau tidak disampaikan berarti retur dianggap tidak terjadi (PMK 81/2024 Pasal 286-288) | Teks |
| Retur bagi pembeli | Mengurangi Pajak Masukan yang sudah dikreditkan. PPN yang tidak dikreditkan mengurangi biaya atau harga pokok (PMK 81/2024 Pasal 286 ayat 1) | Teks |
| Retur yang diganti barang sama | Dianggap bukan retur (PMK 81/2024 Pasal 286 ayat 4) | Teks |
| Biaya yang ditagih penjual, termasuk ongkos kirim | Bagian dari Harga Jual, jadi ikut kena PPN: "semua biaya yang diminta ... karena penyerahan Barang Kena Pajak" (UU PPN Pasal 1 angka 18) | Teks |

Finlite menghitung PPN saat faktur penjualan dibuat, belum saat uang muka diterima.

Sumber: [DJP uang muka dan pelunasan](https://www.pajak.go.id/id/artikel/cara-membuat-faktur-pajak-uang-muka-dan-pelunasan-di-coretax-djp),
[DDTC denda 1%](https://news.ddtc.co.id/berita/nasional/41642/perhatikan-kesesuaian-faktur-pajak-hati-hati-ada-denda-1-dpp),
[Pajakku nota retur PMK 81/2024](https://pajakku.com/artikel/tata-cara-pengurangan-ppn-dan-pajak-barang-mewah-berdasarkan-pmk-812024),
[DDTC isi nota retur](https://news.ddtc.co.id/berita/nasional/1812934/bikin-nota-retur-di-coretax-ini-informasi-yang-wajib-dicantumkan).

## PPN LPG 3 kg

PMK 220/PMK.03/2020 (berkas lama yang dimiliki pemilik produk) **sudah dicabut** sejak 1 April 2022 oleh
PMK 62/PMK.03/2022 Pasal 10. Yang berlaku: PMK 62/2022, diubah PMK 11/2025 Pasal 14.

| Aturan | Isi | Kepastian |
|---|---|---|
| Agen | PPN = **1,1/101,1 × (Harga Jual Agen − HJE)** | Teks |
| Pangkalan | PPN = **1,1/101,1 × (Harga Jual Pangkalan − Harga Jual Agen)** | Teks |
| Versi 1,2/101,2 | Ada di PMK 62/2022, dihapus PMK 11/2025. Jangan dipakai | Teks |
| Versi 10/101 × 10% | Rumus PMK 220/2020 yang sudah dicabut. Jangan dipakai | Teks |
| Sudah termasuk harga | PPN itu sudah termasuk di dalam selisih harga (Pasal 6 ayat 3-4) | Teks |
| HJE | Harga jual eceran di titik serah agen, sudah termasuk PPN dan margin agen | Teks |
| Harga jual sama dengan HJE | Selisih nol, PPN nol | Hasil rumus, Artikel |
| Siapa yang memungut | Hanya yang sudah dikukuhkan PKP. Agen atau pangkalan bukan PKP tidak memungut | Teks |
| Siapa yang melapor | Agen memungut dari pangkalan dan melaporkannya sebagai PPN Keluaran di Coretax agen | Pemilik produk |
| Kode transaksi faktur | **05** (Lampiran huruf C) | Teks |
| Isi faktur | Harga Jual = harga jual agen/pangkalan; DPP = selisihnya; PPN = hasil besaran tertentu | Teks |
| Saat faktur dibuat | Saat penyerahan, atau saat pembayaran bila dibayar lebih dulu | Teks |
| Pajak masukan agen/pangkalan | **Tidak dapat dikreditkan** (Pasal 9 ayat 2) | Teks |
| Bagian subsidi | PPN dibayar pemerintah; fakturnya urusan Badan Usaha, bukan agen | Teks |
| Pembulatan | Contoh resmi 2022 membulatkan ke bawah (Rp68.001); contoh Ortax 2025 Rp68.002; PER-11/PJ/2025 Pasal 129 ke rupiah terdekat. **Finlite: pembulatan biasa, dua angka di belakang koma** (Rp68.001,98), diputuskan pemilik produk 2026-12-30. Bisa direvisi | Keputusan pemilik |
| Ongkos angkut yang ditagih agen ke pangkalan | Aturan umumnya bagian dari Harga Jual, tetapi Harga Jual Agen LPG ditetapkan "pada titik serah Agen" (Pasal 1 angka 11). Apakah ongkos setelah titik serah ikut dihitung, belum jelas | **Periksa** ke konsultan |
| PMK 53/2025 | Tidak mengubah aturan LPG. Yang diubah hanya Pasal 20 PMK 11/2025, tentang PMK 81/2024 | Teks |

Sumber: [PMK 62/2022, JDIH Kemenkeu](https://jdih.kemenkeu.go.id/dok/62-pmk-03-2022/summary),
[PMK 11/2025, salinan DDTC](https://perpajakan.ddtc.co.id/id/sumber-hukum/peraturan-pusat/peraturan-menteri-keuangan-11-tahun-2025),
[PMK 220/2020 (dicabut), JDIH Kemenkeu](https://jdih.kemenkeu.go.id/dok/220-pmk-03-2020/summary),
[contoh 2025, Ortax](https://ortax.org/subjek-pilihan/1/bagaimana-perlakuan-ppn-atas-penyerahan-lpg).

## PPh final UMKM

PP 20/2026 mengubah PP 55/2022, berlaku sejak 22 April 2026.

| Aturan | Isi | Kepastian |
|---|---|---|
| Tarif | 0,5% dari omzet setiap bulan (PP 20/2026 Pasal 56 ayat 2, PP 55/2022 Pasal 60 ayat 1) | Teks |
| Yang boleh | Orang pribadi, PT perorangan, dan koperasi dengan omzet sampai Rp4,8 miliar setahun (Pasal 57 ayat 1) | Teks |
| Jangka waktu | Koperasi 4 tahun pajak sejak terdaftar (Pasal 57 ayat 2 huruf f). Orang pribadi dan PT perorangan tidak dibatasi lagi, karena Pasal 59 dihapus | Teks |
| CV, firma, PT biasa, BUMDes | Tidak termasuk lagi. Yang jangka waktu lamanya belum habis boleh meneruskan sampai habis (Pasal II angka 1 huruf e). Jangka waktu lama (PP 55/2022 Pasal 59): CV, firma, dan BUMDes 4 tahun, PT 3 tahun | Teks |
| Cara menghitung batas Rp4,8 miliar | Seluruh omzet **tahun sebelumnya**: usaha dan pekerjaan bebas, yang final maupun tidak, termasuk dari luar negeri (Pasal 58 ayat 1) | Teks |
| Omzet yang digabung | Suami dan istri, ditambah semua PT perorangan yang mereka dirikan (Pasal 58 ayat 2-3) | Teks |
| Pekerjaan bebas | Tidak boleh: dokter, akuntan, konsultan, pembuat konten, agen asuransi, dan sejenisnya. PT perorangan milik mereka untuk jasa sejenis juga tidak (Pasal 56 ayat 3-4, Pasal 57 ayat 2 huruf b) | Teks |
| Bebas Rp500 juta pertama | Hanya orang pribadi, dihitung kumulatif sejak awal tahun pajak (PP 55/2022 Pasal 60 ayat 2-3) | Teks |
| Omzet lewat batas di tengah tahun | Tetap 0,5% sampai akhir tahun itu, tarif umum mulai tahun berikutnya (PP 55/2022 Pasal 61) | Teks |
| Dasar omzet | Sebelum dikurangi potongan penjualan, potongan tunai, dan potongan sejenis (PP 55/2022 Pasal 60 ayat 4) | Teks |
| Perlakuan retur | Pasal 60 hanya menyebut potongan, tidak menyebut retur | **Periksa** |
| Setor | Tanggal 15 bulan berikutnya, untuk masing-masing tempat usaha (PMK 164/2023 Pasal 7 ayat 2) | Teks |
| Lapor bulanan | Tidak wajib bila tidak ada yang disetor. Setoran yang sudah mendapat NTPN dianggap sudah dilaporkan (PMK 164/2023 Pasal 7 ayat 4-5) | Teks |
| Pembulatan | Dasar pajak dan PPh dibulatkan ke rupiah terdekat, 0,50 ke atas naik (PER-11/PJ/2025 Pasal 129) | Teks |
| Kode setor | KAP 411128, KJS 420 | Artikel, KJS 420 tidak ditemukan di naskah |

Peralihan (PP 20/2026 Pasal II): orang pribadi dan PT perorangan yang sekarang memakai 0,5% tetapi kena larangan pekerjaan
bebas atau penggabungan omzet, hanya boleh meneruskan sampai akhir tahun pajak 2026.

Yang mengatur tata caranya masih PMK 164/2023, terbit sebelum PP 20/2026. Bagian yang bertentangan mengikuti PP 20/2026.

Naskah: [PP 20/2026](../../reference/peraturan/naskah/pp/pp-20-tahun-2026.md),
[PP 55/2022](../../reference/peraturan/naskah/pp/pp-55-tahun-2022.md) (hasil pindai, angka dicocokkan dengan bunyi hurufnya).
Artikel: [OnlinePajak](https://www.online-pajak.com/tentang-pph-final/pph-final-umkm-2026-diperpanjang/),
[Smartlegal](https://smartlegal.id/legal-check-up/2026/06/09/pph-final-umkm-direvisi-pt-cv-dicoret-dari-fasilitas-05/).

## Pemotongan PPh

| Aturan | Isi | Kepastian |
|---|---|---|
| PPh 23 jasa dan sewa selain tanah/bangunan | 2% dari jumlah bruto (UU PPh Pasal 23 ayat 1 huruf c) | Teks |
| PPh 22 pembelian LPG oleh agen | 0,3% dari harga sebelum PPN, dipungut penjual, final bagi agen (PMK 51/2025 Pasal 3 dan 10, menggantikan PMK 81/2024 Pasal 217-225 yang dihapus) | Teks |
| Jasa pengangkutan/ekspedisi | Termasuk jasa yang dipotong PPh 23, kecuali yang diatur Pasal 15 UU PPh (PMK 141/2015 Pasal 1 ayat 6 huruf ba) | Teks |
| PPh 23 lain (dividen, bunga, royalti, hadiah) | 15% (UU PPh Pasal 23 ayat 1 huruf a) | Teks |
| Siapa yang memotong PPh 23 | Badan, BUT, penyelenggara kegiatan, dan instansi pemerintah. Orang pribadi hanya bila ditunjuk DJP (UU PPh Pasal 23 ayat 1 dan 3) | Teks |
| Tidak dipotong PPh 23 | Antara lain sewa guna usaha dengan hak opsi, pembayaran ke bank, dan SHU koperasi ke anggota (UU PPh Pasal 23 ayat 4) | Teks |
| Penerima tanpa NPWP (PPh 23) | Tarif 100% lebih tinggi, jadi 4% atau 30% (UU PPh Pasal 23 ayat 1a) | Teks |
| Dasar PPh 23 jasa | Jumlah bruto **tidak termasuk PPN** (PMK 141/2015 Pasal 1 ayat 1) | Teks |
| Bagian tagihan yang tidak dihitung | Gaji tenaga kerja, pembelian barang, dan talangan ke pihak ketiga, bila ada buktinya. Tanpa bukti, dasarnya seluruh pembayaran (PMK 141/2015 Pasal 1 ayat 3-5) | Teks |
| Dipotong dari UMKM pemakai 0,5% | 0,5% final bila penjual memberi salinan Surat Keterangan; tanpa itu memakai tarif biasa (PMK 164/2023 Pasal 8) | Teks |
| Batas setor PPh 23 dan 4(2) | Tanggal 15 bulan berikutnya (PMK 81/2024 Pasal 94 ayat 2) | Teks |
| Dasar PPh 23 sewa | Naskah yang ada hanya menulis "jumlah bruto". Tidak termasuk PPN tertulis untuk jasa saja | **Periksa** ke konsultan |
| Kapan PPh 23 dipotong | Akhir bulan dibayarkan, disediakan untuk dibayarkan, atau jatuh tempo, mana yang lebih dulu (PP 94/2010 Pasal 15 ayat 3) | Teks |
| Sewa tanah/bangunan | PPh final 4(2), 10% dari jumlah bruto (PP 34/2017 Pasal 4) | Teks |
| Jasa konstruksi (PP 9/2022, berlaku 21 Februari 2022) | 1,75% kualifikasi kecil; 2,65% menengah/besar; 4% tanpa sertifikat; terintegrasi 2,65% / 4%; konsultansi 3,5% / 6% (PP 9/2022 Pasal 3 ayat 1). Angka kedua untuk yang tidak bersertifikat | Teks |
| Evaluasi tarif konstruksi | Ada berita 21 Des 2026 bahwa PP 9/2022 sedang dikaji | **Periksa** |

Sumber: [Ortax PPh 23](https://ortax.org/ketentuan-pph-23-atas-sewa-mesin-kendaraan-dan-harta-lainnya),
[Ortax konstruksi](https://ortax.org/tarif-pph-final-jasa-konstruksi-resmi-diubah-simak-ketentuannya),
[Hukumonline](https://www.hukumonline.com/berita/a/pemerintah-turunkan-tarif-pph-final-jasa-konstruksi--begini-pokok-aturannya-lt6219d983a3ac4).

## Tenggat

| Kewajiban | Setor | Lapor | Kepastian |
|---|---|---|---|
| PPh 21, 22, 23, 25, 26, 4(2) | Tanggal 15 bulan berikutnya | 20 hari setelah masa pajak berakhir | Teks |
| PPN | Akhir bulan berikutnya, sebelum lapor | Akhir bulan berikutnya | Teks |
| SPT Tahunan orang pribadi | - | 3 bulan setelah tahun pajak berakhir (Pasal 169) | Teks |
| SPT Tahunan badan | - | 4 bulan setelah tahun pajak berakhir (Pasal 169) | Teks |

Setor: PMK 81/2024 Pasal 94. Lapor: Pasal 171. Bila jatuh pada Sabtu, Minggu, libur nasional, pemilu, atau cuti bersama,
mundur ke hari kerja berikutnya (Pasal 100 dan 173).

## PPh Badan

| Aturan | Isi | Kepastian |
|---|---|---|
| Tarif umum | 22% (UU PPh Pasal 17 ayat 1 huruf b) | Teks |
| Pasal 31E | Omzet sampai Rp50 miliar: 11% untuk bagian laba kena pajak dari omzet sampai Rp4,8 miliar, sisanya 22% (UU PPh Pasal 31E) | Teks |
| Pasal 31E wajib dipakai | Bukan pilihan, tanpa permohonan | Artikel |
| Kompensasi rugi | Dikurangkan dari laba tahun berikutnya berturut-turut, paling lama 5 tahun (UU PPh Pasal 6 ayat 2) | Teks |
| Penyusutan bukan bangunan | Garis lurus / saldo menurun: kelompok 1 (4 tahun) 25% / 50%; kelompok 2 (8 tahun) 12,5% / 25%; kelompok 3 (16 tahun) 6,25% / 12,5%; kelompok 4 (20 tahun) 5% / 10% (UU PPh Pasal 11, PMK 72/2023) | Teks |
| Penyusutan bangunan | Garis lurus: permanen 20 tahun 5%, tidak permanen 10 tahun 10% (UU PPh Pasal 11 ayat 6) | Teks |
| Kelompok tiap jenis harta | Daftarnya di Lampiran PMK 72/2023. Yang tidak tercantum memakai kelompok 3 | Teks |
| Biaya yang tidak boleh dikurangkan | Daftarnya di UU PPh Pasal 9 ayat 1, antara lain pembagian laba, biaya pribadi pemilik, dan sebagian besar dana cadangan | Teks |
| Pembulatan | Laba kena pajak dibulatkan ke bawah ke ribuan (UU PPh Pasal 17 ayat 4); pajak dibulatkan ke rupiah (PER-11/PJ/2025 Pasal 129) | Teks |
| Omzet untuk Pasal 31E | Semua pendapatan setelah retur dan potongan, termasuk yang sudah final dan bukan objek pajak (PER-11/PJ/2025, SPT Badan Lampiran 8) | Teks |
| Biaya untuk pendapatan final | Tidak boleh dikurangkan (PP 94/2010 Pasal 13) | Teks |
| Mulai penyusutan | Bulan perolehan, tanpa nilai sisa. Bila dijual, sisa nilai bukunya dibebankan di tahun penjualan (UU PPh Pasal 11) | Teks |
| PPh 25 | (Pajak setahun - kredit pajak pihak lain) / 12. PPh 25 yang sudah dibayar tidak ikut dikurangkan, penghasilan tidak teratur dikeluarkan (UU PPh Pasal 25 ayat 1 dan 6) | Teks |
| PPh 25 sebelum SPT dilaporkan | Sama dengan Desember tahun lalu (UU PPh Pasal 25 ayat 2) | Teks |
| PPh 25 tahun pertama | Nol untuk wajib pajak baru (PMK 81/2024 Pasal 237) dan tahun pertama setelah PPh final UMKM (PMK 164/2023 Pasal 16) | Teks |
| Batas setor PPh 25 | Tanggal 15 bulan berikutnya (PMK 81/2024 Pasal 94). Setoran yang sudah divalidasi dianggap sudah dilaporkan (Pasal 171) | Teks |
| PPh 29 | Dilunasi sebelum SPT Tahunan dilaporkan (UU PPh Pasal 29) | Teks |
| Kode koreksi SPT | FPO (penambah) dan FNE (pengurang) diambil dari daftar di PER-11/PJ/2025. Daftar itu untuk SPT orang pribadi; pilihan untuk badan ada di Coretax | Periksa |

Sumber: [DDTC tarif di Coretax](https://news.ddtc.co.id/berita/nasional/1819489/punya-omzet-hingga-rp50-miliar-wp-perlu-pilih-tarif-ini-di-coretax),
[DDTC diskon 50%](https://news.ddtc.co.id/berita/nasional/1802187/diskon-pph-badan-50-bisa-dimanfaatkan-wp-badan-tanpa-lewat-permohonan).

## PPh 21

| Aturan | Isi | Kepastian |
|---|---|---|
| Januari-November | Tarif efektif rata-rata (TER) bulanan: A = TK/0, TK/1, K/0; B = TK/2, TK/3, K/1, K/2; C = K/3 (PP 58/2023 Pasal 2 ayat 4) | Teks |
| Masa pajak terakhir | Desember, atau bulan karyawan berhenti: dihitung setahun dengan tarif Pasal 17, dikurangi potongan bulan-bulan sebelumnya (PMK 168/2023) | Teks |
| Tarif Pasal 17 orang pribadi | Sampai Rp60 juta 5%; Rp250 juta 15%; Rp500 juta 25%; Rp5 miliar 30%; di atasnya 35% (UU PPh Pasal 17 ayat 1 huruf a) | Teks |
| PTKP setahun | Diri sendiri Rp54.000.000; kawin +Rp4.500.000; istri yang penghasilannya digabung +Rp54.000.000; tiap tanggungan +Rp4.500.000, paling banyak 3 orang (PMK 101/2016 Pasal 1) | Teks |
| Tabel TER bulanan lengkap | 125 baris, siap dipakai: [`data/ter-pph21.csv`](../../reference/peraturan/data/ter-pph21.csv). 40 contoh di PMK 168/2023 cocok | Teks |
| TER harian | Sampai Rp450.000 sehari 0%; sampai Rp2.500.000 0,5% (PP 58/2023 Lampiran D) | Teks |
| Biaya jabatan | 5% dari bruto, paling banyak Rp500.000 sebulan dan Rp6.000.000 setahun (PMK 168/2023 Pasal 10) | Teks |
| Upah harian di atas Rp2.500.000 dan bukan pegawai | Tarif Pasal 17 atas 50% dari bruto (PMK 168/2023 Pasal 12) | Teks |
| Tanpa NIK atau NPWP | Pajaknya 120% (UU PPh Pasal 21 ayat 5a) | Teks |
| Kelebihan potong setahun | Dikembalikan ke karyawan paling lambat akhir bulan berikutnya, mengurangi setoran perusahaan (PMK 168/2023 Pasal 21) | Teks |
| Setor dan lapor | Setor tanggal 15, lapor tanggal 20 bulan berikutnya (PMK 81/2024 Pasal 94 dan 171) | Teks |

Sumber: [PMK 168/2023](https://jdih.kemenkeu.go.id/dok/pmk-168-tahun-2023/summary),
[Leaflet TER DJP](https://pajak.go.id/sites/default/files/2024-02/Leaflet%20PPh%2021%20TER.pdf).

## Impor Coretax

Coretax menerima XML, bukan CSV. DJP menyediakan template dan konverter, termasuk untuk bukti potong
unifikasi (BPPU): [halaman template DJP](https://www.pajak.go.id/id/reformdjp/coretax/template-xml-dan-converter-excel-ke-xml).
Berkasnya perlu diunduh manual pada awal Fase 4.
