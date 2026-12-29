# Fase 2: PPh final UMKM 0,5%

Hasil: setiap akhir bulan pengguna melihat omzet, pajak terutang, tombol posting, dan pencatatan setoran.

## Alur

1. Profil pajak menentukan **boleh atau tidak**: bentuk usaha, tahun terdaftar, dan omzet. CV dan PT biasa
   yang masa pakainya habis diarahkan ke tarif umum (Fase 5).
2. Sistem mengambil omzet bulan itu dari akun pendapatan yang ditandai "omzet usaha", termasuk rekap
   Kasir. PPN tidak ikut.
3. Pengguna bisa menambah omzet di luar Finlite, karena batas Rp4,8 miliar dan bebas Rp500 juta dihitung
   gabungan.
4. Posting, lalu catat setoran: tanggal, kode billing, NTPN, dan akun kas/bank.

## Keadaan kode

Faktur menjurnal pendapatan **sebelum diskon** dan diskon ke akun terpisah
(`SalesInvoiceService::invoiceRevenueJournalLines`), dan jurnal Kasir juga memisahkan diskon. Jadi omzet
sebelum diskon bisa diambil dari kredit akun pendapatan. Yang perlu diperiksa: jurnal balik dan retur.

## Contoh hitungan (dijadikan tes)

Orang pribadi, omzet Januari-Agustus Rp480 juta, September Rp60 juta:

- Kena pajak: 540 − 500 = Rp40 juta
- PPh: 0,5% × 40.000.000 = **Rp200.000**

PT perorangan dengan omzet September yang sama, tanpa bebas Rp500 juta: 0,5% × 60.000.000 = **Rp300.000**.

| Jurnal | Debit | Kredit |
|---|---|---|
| Akhir bulan | Beban PPh Final | Utang PPh Final |
| Saat setor | Utang PPh Final | Kas/Bank |

## Tes wajib

- Melewati Rp500 juta di tengah bulan; melewati Rp4,8 miliar di tengah tahun.
- Faktur yang di-void atau mundur tanggal setelah bulan itu diposting: tampil sebagai selisih, tidak diubah
  diam-diam.
- Posting dua kali untuk bulan yang sama ditolak.
