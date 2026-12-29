# Fase 3: Pemotongan PPh 23 dan 4(2)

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
ikut membatalkan bukti potongnya, kecuali sudah dilaporkan: saat itu ditolak dengan penjelasan.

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
