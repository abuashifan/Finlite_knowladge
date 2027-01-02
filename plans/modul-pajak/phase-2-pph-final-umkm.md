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
  dan **final untuk penyalur/agen** (PMK 51/2025 Pasal 3, 5, dan 10). Jadi omzet yang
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
sebelum diskon bisa diambil dari kredit akun pendapatan. Retur dan diskon
pelunasan dikenali dari jenis jurnalnya bila memakai akun penjualan yang sama.

## Yang dibangun (2026-12-30)

Menunya Pajak > PPh Final UMKM. Halaman tahun menampilkan 12 bulan, syarat skema, dan pengaturan omzet. Halaman
bulan menampilkan rumus langkah demi langkah, peraturan yang dipakai, dan pendapatan yang ikut atau tidak ikut dihitung.

- **Omzet dibaca dari jurnal**, menurut perlakuan akun pendapatan: omzet usaha, sudah kena PPh final lain, bukan hasil
  usaha, retur, atau potongan. Pilihan awalnya tebakan dari nama akun, dan ditandai "tebakan" sampai disimpan pengguna.
- **Potongan tidak dikurangkan** (PP 55/2022 Pasal 60). **Retur** tidak disebut peraturan, jadi awalnya tidak
  dikurangkan dan bisa diubah per tahun.
- **Isian tambahan per bulan**: omzet di luar Finlite, omzet yang tidak kena 0,5% (mis. LPG 3 kg), dan PPh yang sudah
  dipotong pembeli.
- **Kelayakan hanya peringatan.** Yang menahan posting: profil pajak belum diisi atau memakai tarif umum, bulan belum
  selesai, periode terkunci, dan akun pajak belum dipilih.
- **Setelah posting**, perubahan tampil sebagai selisih. "Hitung Ulang" mengganti jurnalnya tanpa mengubah setoran.
- **Tanpa pajak yang harus disetor**, tidak ada jurnal. SPT Masa juga tidak wajib (PMK 164/2023 Pasal 7 ayat 4).
- **Pembulatan** ke rupiah terdekat (PER-11/PJ/2025 Pasal 129).
- **Batas setor** tanggal 15, digeser ke Senin bila jatuh di Sabtu atau Minggu. Libur nasional tidak diketahui sistem,
  jadi hanya ditulis sebagai catatan.
- **Sudah Dibayar Sebelumnya** (2027-01-02): bulan yang pajaknya sudah dibayar dan dicatat sebelum memakai menu Pajak cukup
  ditandai. Tidak ada jurnal, jadi pajaknya tidak tercatat dua kali dan tetap bisa dipakai setelah tutup buku. Bulan itu tidak
  bisa diposting sampai tandanya dihapus. Jumlah yang berbeda dari hitungan Finlite tampil sebagai peringatan.
- Tabel `tax_payments` umum untuk semua jenis pajak, dipakai lagi di Fase 3 dan 4.

Setoran seharusnya per tempat usaha (PMK 164/2023 Pasal 7 ayat 2). Hitungannya satu untuk seluruh perusahaan, dan pengguna
mencatat beberapa setoran untuk satu bulan.

Batasnya: sistem tidak menggabungkan omzet suami/istri atau perusahaan lain, dan tidak memindahkan kelebihan setor
ke bulan lain. Pengguna mengisinya sendiri dan diarahkan bertanya ke konsultan. Penjualan LPG 3 kg di faktur memunculkan
peringatan, tetapi tidak dikeluarkan otomatis karena perlakuannya belum pasti.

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
