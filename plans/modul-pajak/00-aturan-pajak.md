# Aturan pajak yang dipakai

Dikumpulkan 2026-12-29. **Bukan nasihat pajak.** Kolom "Kepastian":

- **Teks**: dibaca dari naskah peraturannya (salinan DDTC/Pajakku).
- **Artikel**: dari media atau situs pajak, belum dicocokkan ke naskah.
- **Periksa**: belum ada sumber yang cukup, wajib dipastikan sebelum fasenya dikerjakan.

Situs pajak.go.id menolak dibaca otomatis dari lingkungan kerja ini, jadi naskahnya perlu dibuka manual.

## Faktur pajak PKP

| Aturan | Isi | Kepastian |
|---|---|---|
| Uang muka | Faktur pajak dibuat saat pembayaran diterima, walau barang belum dikirim (UU PPN Pasal 13 ayat 1a, PER-11/2025 Pasal 31) | DJP |
| Terlambat atau tidak membuat faktur | Denda 1% dari DPP, di luar PPN yang ditagih | Artikel |
| Retur | Dikurangkan di masa pajak saat barang dikembalikan, lewat nota retur elektronik yang dibuat pembeli di Coretax. Nota yang tidak dibuat atau tidak disampaikan dianggap tidak ada retur (PMK 81/2024 Pasal 286-290) | Artikel |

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
| Kode transaksi faktur | **05** (Lampiran huruf C) | Teks |
| Isi faktur | Harga Jual = harga jual agen/pangkalan; DPP = selisihnya; PPN = hasil besaran tertentu | Teks |
| Saat faktur dibuat | Saat penyerahan, atau saat pembayaran bila dibayar lebih dulu | Teks |
| Pajak masukan agen/pangkalan | **Tidak dapat dikreditkan** (Pasal 9 ayat 2) | Teks |
| Bagian subsidi | PPN dibayar pemerintah; fakturnya urusan Badan Usaha, bukan agen | Teks |
| Pembulatan | Contoh resmi 2022 membulatkan ke bawah (Rp68.001); contoh Ortax 2025 Rp68.002 | **Periksa** di Coretax |
| Perlakuan pajak ongkos angkut agen | - | **Periksa** |
| PMK 53/2025 | Tidak mengubah aturan LPG | Artikel (dibaca dari salinan) |

Sumber: [PMK 62/2022, JDIH Kemenkeu](https://jdih.kemenkeu.go.id/dok/62-pmk-03-2022/summary),
[PMK 11/2025, salinan DDTC](https://perpajakan.ddtc.co.id/id/sumber-hukum/peraturan-pusat/peraturan-menteri-keuangan-11-tahun-2025),
[PMK 220/2020 (dicabut), JDIH Kemenkeu](https://jdih.kemenkeu.go.id/dok/220-pmk-03-2020/summary),
[contoh 2025, Ortax](https://ortax.org/subjek-pilihan/1/bagaimana-perlakuan-ppn-atas-penyerahan-lpg).

## PPh final UMKM

PP 20/2026 mengubah PP 55/2022, berlaku sejak 22 April 2026.

| Aturan | Isi | Kepastian |
|---|---|---|
| Tarif | 0,5% dari omzet bulanan | Artikel |
| Batas omzet | Rp4,8 miliar setahun; digabung suami, istri, dan semua PT perorangan milik mereka | Artikel (2 sumber) |
| Yang boleh (baru) | Orang pribadi, PT perorangan, koperasi (4 tahun pajak) | Artikel (2 sumber) |
| CV, firma, PT biasa, BUMDes | Tidak boleh untuk yang baru. Yang sudah memakai hanya menghabiskan sisa jangka waktu lama (CV/firma 4 tahun, PT 3 tahun) | Artikel (2 sumber) |
| Bebas Rp500 juta pertama | Hanya orang pribadi, per tahun pajak | Artikel |
| Omzet lewat batas di tengah tahun | Tetap 0,5% sampai akhir tahun itu, tarif umum mulai tahun berikutnya | Artikel |
| Dasar omzet | Sebelum dikurangi diskon dan potongan | Artikel |
| Perlakuan retur, jangka waktu PT perorangan | - | **Periksa** |
| Setor | Tanggal 15 bulan berikutnya, KAP-KJS 411128-420 | Artikel |

Sumber: [OnlinePajak](https://www.online-pajak.com/tentang-pph-final/pph-final-umkm-2026-diperpanjang/),
[Smartlegal](https://smartlegal.id/legal-check-up/2026/06/09/pph-final-umkm-direvisi-pt-cv-dicoret-dari-fasilitas-05/),
[Kompas](https://money.kompas.com/read/2026/05/31/091202726/aturan-pph-final-umkm-05-persen-direvisi-ini-wajib-pajak-yang-berhak?page=all).
Naskah: [PP 20/2026](https://www.pajak.go.id/sites/default/files/2026-06/Peraturan%20Pemerintah%20nomor%2020%20Tahun%202026.pdf) (buka manual).

## Pemotongan PPh

| Aturan | Isi | Kepastian |
|---|---|---|
| PPh 23 jasa dan sewa selain tanah/bangunan | 2% dari jumlah bruto | Artikel, materi DJP |
| PPh 23 lain (dividen, bunga, royalti) | 15% | Materi DJP |
| Penerima tanpa NPWP (PPh 23) | Tarif dua kali lipat | Artikel, materi DJP |
| Dasar tidak termasuk PPN | - | **Periksa** |
| Saat terutang PPh 23 sewa | Saat dibayar, disediakan untuk dibayar, atau jatuh tempo | Artikel |
| Sewa tanah/bangunan | PPh final 4(2), 10% | [PP 34/2017](https://jdih.kemenkeu.go.id/dok/pp-34-tahun-2017/evaluasi), berlaku 2 Januari 2018 |
| Jasa konstruksi (PP 9/2022, berlaku 21 Februari 2022) | 1,75% kualifikasi kecil; 2,65% menengah/besar; 4% tanpa sertifikat; terintegrasi 2,65% / 4%; konsultansi 3,5% / 6% | Artikel (2 sumber) |
| Evaluasi tarif konstruksi | Ada berita 21 Des 2026 bahwa PP 9/2022 sedang dikaji | **Periksa** |

Sumber: [Ortax PPh 23](https://ortax.org/ketentuan-pph-23-atas-sewa-mesin-kendaraan-dan-harta-lainnya),
[Ortax konstruksi](https://ortax.org/tarif-pph-final-jasa-konstruksi-resmi-diubah-simak-ketentuannya),
[Hukumonline](https://www.hukumonline.com/berita/a/pemerintah-turunkan-tarif-pph-final-jasa-konstruksi--begini-pokok-aturannya-lt6219d983a3ac4).

## Tenggat

| Kewajiban | Setor | Lapor | Kepastian |
|---|---|---|---|
| PPh 21, 23, 4(2), 25 | Tanggal 15 bulan berikutnya | PPh unifikasi 20 hari setelah masa pajak berakhir | Artikel |
| PPN | Akhir bulan berikutnya, sebelum lapor | Akhir bulan berikutnya | Artikel |
| Tenggat lapor PPh 21 | - | - | **Periksa** |

Bila jatuh pada hari libur, mundur ke hari kerja berikutnya. Sumber:
[Ortax unifikasi](https://ortax.org/batas-waktu-setor-dan-lapor-pph-unifikasi),
[Ortax PMK 81/2024](https://ortax.org/jatuh-tempo-pembayaran-pajak-masa-menurut-pmk-81-2024).

## PPh Badan

| Aturan | Isi | Kepastian |
|---|---|---|
| Tarif umum | 22% | Artikel |
| Pasal 31E | Omzet sampai Rp50 miliar: 11% untuk bagian laba kena pajak dari omzet sampai Rp4,8 miliar, sisanya 22% | Artikel |
| Pasal 31E wajib dipakai | Bukan pilihan, tanpa permohonan | Artikel |
| Kompensasi rugi, kelompok penyusutan fiskal, koreksi fiskal | - | **Periksa** |

Sumber: [DDTC tarif di Coretax](https://news.ddtc.co.id/berita/nasional/1819489/punya-omzet-hingga-rp50-miliar-wp-perlu-pilih-tarif-ini-di-coretax),
[DDTC diskon 50%](https://news.ddtc.co.id/berita/nasional/1802187/diskon-pph-badan-50-bisa-dimanfaatkan-wp-badan-tanpa-lewat-permohonan).

## PPh 21

| Aturan | Isi | Kepastian |
|---|---|---|
| Januari-November | Tarif efektif rata-rata (TER) bulanan: A = TK/0, TK/1, K/0; B = TK/2, TK/3, K/1, K/2; C = K/3 | Artikel |
| Desember | Dihitung setahun dengan tarif Pasal 17, dikurangi potongan Jan-Nov | Materi DJP |
| Tabel TER lengkap dan PTKP yang berlaku | - | **Periksa** |

Sumber: [PMK 168/2023](https://jdih.kemenkeu.go.id/dok/pmk-168-tahun-2023/summary),
[Leaflet TER DJP](https://pajak.go.id/sites/default/files/2024-02/Leaflet%20PPh%2021%20TER.pdf).

## Impor Coretax

Coretax menerima XML, bukan CSV. DJP menyediakan template dan konverter, termasuk untuk bukti potong
unifikasi (BPPU): [halaman template DJP](https://www.pajak.go.id/id/reformdjp/coretax/template-xml-dan-converter-excel-ke-xml).
Berkasnya perlu diunduh manual pada awal Fase 4.
