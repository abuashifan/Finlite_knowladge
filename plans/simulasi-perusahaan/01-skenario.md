# Skenario

Semua angka dalam rupiah. Daftar jurnal yang diharapkan, satu per satu, ada di [kunci-jurnal.csv](kunci-jurnal.csv). Tanggal
di berkas itu yang dipakai bila di sini hanya disebut bulannya.

# A. PT Simulasi Niaga

## Data dasar

| Data | Isi |
|---|---|
| Template akun | Perdagangan Umum |
| Mode transaksi | `draft_then_post`, supaya simpan dan posting teruji terpisah |
| Pajak | PKP sejak 2 Jan 2026, PPN 11%, badan usaha PT, skema PPh tarif umum, terdaftar 2026 |
| Akun tambahan | 1160 Sewa Dibayar di Muka, 6131 Beban Pesangon, 6180 Beban Sumbangan, 6190 Denda Pajak |
| Produk | A: Penanak Nasi. B: Kipas Angin. Keduanya kena PPN 11%. C: Jasa Pemasangan, kena PPN 11% |
| Gudang | Satu |
| Pelanggan | PT Pelanggan Simulasi, punya NPWP |
| Pemasok | Pemasok barang (PKP), pemilik gudang, kantor jasa akuntansi dan konsultan (bukan PKP, punya NPWP) |
| Karyawan | K1 Kepala Toko: K/1, gaji 12.000.000. K2 Staf: TK/0, gaji 6.000.000. Keduanya pegawai tetap dan punya NIK |
| Potongan gaji | Iuran pensiun 3% dari gaji pokok, disetor tanggal 10 bulan berikutnya |

Penyederhanaan: iuran BPJS bagian perusahaan tidak disimulasikan, dan THR dicatat di gaji Maret.

## Pendirian (2-6 Januari 2026)

| Tanggal | Kejadian | Menu |
|---|---|---|
| 2 Jan | Setoran modal 500.000.000 ke Bank | Penerimaan Lainnya |
| 2 Jan | Isi kas kecil 5.000.000 | Transfer Antar Rekening |
| 5 Jan | Jasa konsultan pendirian 10.000.000, potong PPh 23 2% | Pembayaran Lainnya |
| 5 Jan | Sewa gudang 12 bulan 24.000.000, potong PPh 4(2) 10% | Pembayaran Lainnya ke akun 1160 |
| 6 Jan | Pikap 120.000.000 dan peralatan 48.000.000, ditambah PPN, langsung dibayar | Faktur Pembelian jenis aset, Pembayaran Pembelian |
| 6 Jan | Aset mulai dipakai. Pikap 5 tahun, peralatan 4 tahun, garis lurus tanpa nilai sisa | Daftar Aset |

Untuk pajak: pikap kelompok 2 (8 tahun), peralatan kelompok 1 (4 tahun), garis lurus.

## Pembelian barang

Alur lengkap: Permintaan, Pesanan, Penerimaan Barang, lalu Faktur Pembelian. Dibayar bulan berikutnya.

| Tanggal | A (unit x harga) | B (unit x harga) |
|---|---|---|
| 7 Jan 2026 | 400 x 300.000 | 500 x 150.000 |
| 7 Apr 2026 | 400 x 300.000 | 500 x 150.000 |
| 7 Jul 2026 | 340 x 320.000 | 500 x 150.000 |
| 7 Okt 2026 | 380 x 316.000 | 500 x 150.000 |
| 7 Jan 2027 | 400 x 316.000 | 500 x 150.000 |
| 7 Apr 2027 | 300 x 316.000 | 450 x 150.000 |

Setelah pembelian Juli, harga rata-rata A harus tepat 316.000 (85 unit lama dan 340 unit baru).

## Kejadian tiap bulan

| Tanggal | Kejadian | Berlaku |
|---|---|---|
| 10 | Jual 120 A dan 160 B, tempo ke bulan berikutnya. 2026: A 500.000, B 250.000. 2027: A 575.000, B 290.000 | Jan 2026 - Jun 2027 |
| 12 | Terima pelunasan faktur bulan lalu | Feb 2026 - Jul 2027 |
| 28 | Listrik dan internet 2.000.000 | Jan 2026 - Jul 2027 |
| Akhir bulan | Gaji: beban gaji, potongan, PPh 21, dibayar dari Bank | Jan 2026 - Jul 2027 |
| Akhir bulan | Penyesuaian sewa 2.000.000 | Jan 2026 - Jul 2027 |
| Akhir bulan | Penyusutan lewat Tutup Buku bulanan | Feb 2026 - Jul 2027 |
| Akhir bulan | Biaya admin bank 50.000, lalu rekonsiliasi bank | Semua bulan |
| Akhir bulan | Pindahkan PPN Masukan ke PPN Keluaran dengan Jurnal Umum | Selama ada PPN |
| Bulan berikutnya | Setor PPh 21, 23, 4(2) dan PPN menurut tenggat di Kalender Pajak, lalu tandai sudah lapor | Selama ada utang |

Tenggat ikut diuji. Contohnya PPh masa Januari 2026 jatuh 18 Februari, karena tanggal 15 hari Minggu lalu libur Imlek.

## Kejadian khusus 2026

| Bulan | Kejadian |
|---|---|
| Feb | Uang muka pelanggan 20.000.000 tanggal 5, dipakai di faktur tanggal 10 |
| Mar | Retur penjualan 5 A dari faktur Maret. THR satu kali gaji |
| Mar, Jun, Sep, Des | Jasa akuntansi 3.000.000, potong PPh 23 2% |
| Mei | Retur pembelian 10 B dari faktur April, sebelum dilunasi |
| Jun | Stok opname: B kurang 4 unit |
| Jul | Perlengkapan 1.500.000 dari kas kecil |
| Agu | Jasa pemasangan 10.000.000 ditambah PPN. Sumbangan 5.000.000 |
| Sep | Pelanggan membayar jasa pemasangan dipotong PPh 23 200.000 |
| Nov | Diskon 2% di faktur penjualan. Denda pajak 100.000 |
| Des | Bunga bank 500.000, dipotong pajak final 100.000. Gaji bulan terakhir memakai hitungan setahun |

## Tahun 2027 sebelum bubar

| Tanggal | Kejadian |
|---|---|
| 2 Jan | Perpanjang langganan dan Add-on, hitung PPh Badan 2026, tutup buku 2026 |
| 5 Jan | Sewa gudang 7 bulan 14.000.000, potong PPh 4(2) |
| Mar | THR. Jasa akuntansi 3.000.000 (juga Juni) |
| 15 Apr | Setor PPh 29 tahun 2026, lalu tandai SPT Tahunan dilaporkan di bulan April |
| 28 Apr | Dividen 50.000.000 dari laba 2026 |
| Mei, Jun, Jul | Setor angsuran PPh 25 masa April, Mei, dan Juni |

## Pembubaran 2027

| Tanggal | Kejadian |
|---|---|
| 1 Jul | Keputusan bubar. Permohonan angsuran PPh 25 nihil mulai masa Juli dianggap disetujui. **Periksa** syaratnya |
| 20 Jul | Obral sisa stok 65 A @250.000 dan 56 B @125.000, ditambah PPN, tunai |
| 31 Jul | Gaji terakhir. PPh 21 dihitung setahun, kelebihan potong dikembalikan ke karyawan |
| 31 Jul | Pesangon 24.000.000 dan 12.000.000. Dianggap pajak final 0% karena sampai Rp50 juta. **Periksa** |
| 10 Agu | Jual pikap 90.000.000 dan peralatan 20.000.000, ditambah PPN (UU PPN Pasal 16D) |
| 16 Agu | Sisa kas kecil masuk Bank |
| 20 Sep | Jasa likuidator (badan usaha) 15.000.000, potong PPh 23 |
| Sep-Des | SPT PPN tetap dilaporkan nihil sampai status PKP dicabut |
| 15 Des | Kelebihan PPh 21 sebesar 3.316.000 dikembalikan negara. Anggapan simulasi; kenyataannya bisa lebih lama |

## Penutupan akhir (jam dimajukan ke 3 Januari 2028)

1. Pastikan langganan dan Add-on masih aktif. Coba juga saat sudah habis, untuk menguji celah nomor 5.
2. Posting PPh Badan 2027, lalu catat setoran PPh 29 bertanggal 31 Desember 2027.
3. Bagikan seluruh saldo Bank: modal 500.000.000, selebihnya dari Laba Ditahan. Jurnal Umum bertanggal 31 Desember 2027.
   Kelebihan di atas modal diperlakukan sebagai dividen. **Periksa** pajaknya di pihak pemegang saham.
4. Tutup buku 2027. Semua akun harus nol.
5. Ekspor semua laporan dan kertas kerja, lalu buka berkasnya untuk memastikan isinya terbaca.
6. Hapus perusahaan, pulihkan dari admin, dan cocokkan lagi neracanya sebelum dihapus kembali.

# B. Toko Simulasi

Orang pribadi, bukan PKP, skema PPh final UMKM. Tahun 2026 saja.

| Langkah | Isi |
|---|---|
| Saldo Awal 1 Jan 2026 | Kas 20.000.000, Bank 80.000.000, Persediaan 30.000.000 (1.000 paket @30.000), Utang 10.000.000, Modal 120.000.000 |
| Januari | Bayar utang awal 10.000.000 |
| Tiap bulan | Jual 1.200 paket @50.000 tunai, biaya usaha 5.000.000 |
| Jan-Nov | Beli 1.200 paket @30.000 tunai |
| Desember | Beli 200 paket, sehingga stok habis di akhir tahun |
| Pajak | Posting dan setor PPh final setelah omzet setahun melewati 500.000.000 |
| Penutupan | Setoran masa Desember dicatat 31 Desember, sisa uang diambil pemilik, lalu tutup buku |

Aturan PPh final berubah 22 April 2026 (PP 20/2026), jadi periksa juga dasar hukum yang tampil sebelum dan sesudahnya.
