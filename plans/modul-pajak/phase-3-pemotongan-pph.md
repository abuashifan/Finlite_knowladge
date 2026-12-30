# Fase 3: Pemotongan PPh 23 dan 4(2)

**Status: ✅ live 2026-12-30** (backend PR 82, frontend PR 59). Yang dibangun ada di bagian terakhir.

Ada dua arah, dan keduanya perlu.

## A. Kita memotong (membayar jasa atau sewa)

Tempat: **Kas Keluar**, karena Faktur Pembelian hanya menerima barang stok dan aset tetap. Baris Kas Keluar
mendapat pilihan jenis pemotongan. Tarif diisi dari katalog menurut tanggal dan status NPWP penerima.

Contoh: jasa servis Rp10.000.000 ditambah PPN Rp1.100.000, penerima punya NPWP. PPh 23 = 2% × 10.000.000.

| Akun | Debit | Kredit |
|---|---:|---:|
| Beban Jasa | 10.000.000 | |
| PPN Masukan | 1.100.000 | |
| Utang PPh 23 | | 200.000 |
| Kas/Bank | | 10.900.000 |

Tanpa NPWP: PPh Rp400.000, kas keluar Rp10.700.000.

Setiap pemotongan masuk daftar **bukti potong**. Nomor resmi dari Coretax diisi kemudian. Void Kas Keluar
ikut membatalkan bukti potongnya, kecuali nomor resminya sudah diisi: saat itu ditolak dengan penjelasan.

**Batasan**: jasa yang ditagih tetapi belum dibayar tidak bisa dicatat sebagai tagihan, padahal PPh bisa
terutang lebih dulu. Membuka baris jasa di Faktur Pembelian ditunda untuk dibahas khusus
oleh pemilik produk (README, nomor 5).

## B. Pelanggan memotong (kita dibayar kurang)

Tempat: **Penerimaan Penjualan**. Setiap faktur mendapat isian "PPh dipotong pelanggan".

Contoh: faktur jasa Rp10.000.000, pelanggan mentransfer Rp9.800.000.

| Akun | Debit | Kredit |
|---|---:|---:|
| Kas/Bank | 9.800.000 | |
| PPh 23 Dibayar di Muka | 200.000 | |
| Piutang Usaha | | 10.000.000 |

**Tidak boleh lewat kolom diskon pelunasan.** Pemilik produk sudah menegaskan potongan penjualan tidak boleh
tercampur dengan hal lain, dan laporan penerimaan membaca kolom itu sebagai diskon. PPh yang dipotong
mendapat kolom sendiri di Rekap Faktur dan Pelunasan.

Layar juga menampilkan bukti potong yang belum diterima dari pelanggan.

## Tes wajib

- Tarif NPWP dan tanpa NPWP; tarif berubah di antara dua tanggal; PPN tidak ikut dasar.
- Pelunasan sebagian, beberapa faktur sekaligus, lalu void.
- Arus kas langsung: yang tampil hanya uang yang benar-benar keluar atau masuk.

## Yang dibangun

- **Tempat mengisi**: kolom "PPh Dipotong" di Kas Keluar (menu Pembayaran Lainnya) dan Penerimaan Penjualan. Hanya
  muncul bila add-on Pajak aktif. Dokumen lama yang sudah memuat potongan tetap bisa diposting, dilihat, dan dibatalkan.
- **Tarif** dari katalog menurut tanggal dokumen. Jenis baru cukup ditambah di katalog dengan satuan persen. Tanpa NPWP
  hanya PPh 23 yang menjadi dua kali; PPh 4(2) tidak. Dialognya menampilkan rumus dan dasar hukumnya.
- **Dasar PPh** boleh lebih kecil dari jumlah baris (barang atau upah yang ditagih terpisah), tidak boleh lebih besar.
- **Tarif berubah setelah draf disimpan**, misalnya NPWP penerima baru diisi: posting ditolak sampai draf disimpan ulang,
  supaya uang yang keluar tidak berubah diam-diam.
- **Dipotong pelanggan**: angkanya mengikuti bukti potong, hitungan Finlite hanya usulan. PPh 23 masuk PPh 23 Dibayar di
  Muka; PPh 4(2) langsung menjadi Beban PPh Final.
- **Layar Pajak > Bukti Potong PPh**: yang harus disetor per bulan dan jenis dengan batas tanggal 15, daftar bukti,
  nomor resminya, setoran, dan bukti dari pelanggan yang belum diterima.
- **Kas Keluar dibatalkan setelah pajaknya disetor**: setorannya tetap ada dan tampil sebagai lebih setor.
- **PPh final UMKM**: potongan 0,5% dari pelanggan otomatis mengurangi setoran bulan itu. Isian tambahannya hanya untuk
  potongan yang belum dicatat di Penerimaan Penjualan.
- **Retur** atas faktur yang PPh-nya dipotong hanya bisa mengembalikan uang yang diterima, bukan PPh yang sudah disetor pelanggan.
- **Laporan**: kolom PPh Dipotong di Rekap Faktur dan Pelunasan, baris sendiri di Jembatan Akrual ke Kas. Di pendapatan
  basis kas, potongan mengurangi pendapatan, bukan PPN.
- **Peringatan, tidak mengunci**: perusahaan orang pribadi yang memotong PPh 23, penerima perorangan (biasanya PPh 21),
  dan perusahaan UMKM yang dipotong PPh 23 padahal bisa 0,5% dengan Surat Keterangan.

Belum ada: ekspor ke Coretax (Fase 4), PPh 21 perorangan (Fase 6), dan pemotongan atas jasa yang ditagih tetapi belum dibayar.
