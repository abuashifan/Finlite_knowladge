# Fase 2: PPh final UMKM 0,5%

Hasil: setiap akhir bulan pengguna melihat omzet, pajak terutang, tombol posting, dan pencatatan setoran.

## Alur

1. Profil pajak menentukan **boleh atau tidak**: bentuk usaha, tahun terdaftar, dan omzet. CV dan PT biasa
   yang masa pakainya habis diarahkan ke tarif umum (Fase 5). Pekerjaan bebas (dokter, konsultan, pembuat konten,
   dan sejenisnya) juga tidak boleh.
2. Sistem mengambil omzet bulan itu dari akun pendapatan yang ditandai "omzet usaha", termasuk rekap
   Kasir. PPN tidak ikut.
3. Pengguna bisa menambah omzet di luar Finlite, karena batas Rp4,8 miliar dan bebas Rp500 juta dihitung
   gabungan.
4. Posting, lalu catat setoran: tanggal, kode billing, NTPN, dan akun kas/bank.

## Dasar hitungan: semua omzet, bukan centang "Kena PPN"

Pertanyaan pemilik produk 2026-12-29. Centang "Kena PPN" hanya untuk PPN dan **tidak dipakai** di PPh.

- PPh final UMKM: 0,5% dari seluruh omzet usaha, termasuk penjualan tanpa PPN.
- Tarif umum (Fase 5): dari laba, juga dari seluruh pendapatan dikurangi biaya.
- Dikecualikan: pendapatan yang sudah kena PPh final sendiri (mis. sewa tanah/bangunan). Penandanya di akun
  pendapatan, bukan di faktur.
- **PPh 22 agen LPG:** 0,3% dari harga beli sebelum PPN, dipungut penjual (Pertamina) saat perintah pengeluaran barang,
  dan **final untuk penyalur/agen** (PMK 81/2024 Pasal 218 ayat 1 huruf c, 220 ayat 6, 225 ayat 2). Jadi omzet yang
  sudah tercakup pungutan ini tidak kena 0,5% lagi (PP 20/2026 Pasal 56 ayat 3 huruf c).
- **Selisih harga di atas HJE, periksa:** artikel di [situs DJP](https://www.pajak.go.id/en/node/108316) menyebut PPh 22 dari
  penjualan LPG oleh Pertamina bersifat final hanya sampai HJE, sedangkan selisih harga agen di atas HJE dikenai
  tarif umum atau 0,5%. Kalau masih berlaku, omzet agen untuk PPh adalah selisihnya, bukan harga jual penuh.
  Artikelnya belum bisa dibuka penuh dan masih merujuk PP 23/2018, jadi wajib ditanyakan ke konsultan.

## Laporan selisih PPN dan PPh (disetujui dan dikerjakan 2026-12-29)

Kantor pajak membandingkan omzet di SPT PPN dengan SPT Tahunan PPh
([ekualisasi](https://news.ddtc.co.id/literasi/kamus/11076/apa-itu-ekualisasi-pajak)). Selisih boleh ada selama
bisa dijelaskan. Menunya Laporan > Pajak > Selisih PPN dan PPh.

- Pendapatan di Laba Rugi, lalu penyebabnya satu per satu, sampai dasar PPN di laporan PPN Keluaran:
  pendapatan di luar faktur, Kasir, retur yang tidak mengurangi dasar PPN, diskon pelunasan, faktur tanpa PPN (dengan
  dan tanpa alasan), LPG 3 kg, dan barang tanpa PPN di faktur kena PPN.
- Tiap baris punya penjelasan, tanda "Perlu dicek" atau "Biasanya wajar", dan daftar transaksinya.
- Yang tidak bisa dijelaskan tampil sebagai "Selisih belum terjelaskan", tidak disembunyikan.
- Uang muka pelanggan dan diskon faktur ditulis sebagai catatan, karena tidak mengubah selisih tetapi bisa mengubah
  laporan ke kantor pajak.
- Perusahaan PKP yang melepas centang "Kena PPN" di Faktur Penjualan melihat peringatan singkat dan bisa mengisi
  alasan. Tidak wajib, dan bisa diisi belakangan dari laporan walau faktur sudah diposting.

Batasnya: angkanya dari catatan di Finlite, bukan SPT yang sudah dilaporkan.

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
