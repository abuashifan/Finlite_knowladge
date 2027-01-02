# Tracker Modul Pajak

Satu-satunya tempat status. Perbarui di commit yang sama dengan pekerjaannya.
Status: ⬜ belum · 🔄 dikerjakan · ⏸️ menunggu · ✅ selesai dan sudah di `main`

## Ringkasan

| Fase | Isi | Status | Backend | Frontend | Disetujui konsultan |
|---|---|---|---|---|---|
| - | PPN otomatis/manual, PKP, daftar tarif (paket inti) | ✅ live 2026-12-29 | [PR 74](https://github.com/abuashifan/laravel_backend/pull/74) | [PR 52](https://github.com/abuashifan/react_frontend/pull/52) | - |
| 0 | Fondasi add-on | ✅ live 2026-12-29 | [PR 77](https://github.com/abuashifan/laravel_backend/pull/77) | [PR 54](https://github.com/abuashifan/react_frontend/pull/54) | tidak perlu |
| - | Laporan selisih PPN dan PPh, alasan faktur tanpa PPN (paket inti) | ✅ live 2026-12-29 | [PR 78](https://github.com/abuashifan/laravel_backend/pull/78) | [PR 55](https://github.com/abuashifan/react_frontend/pull/55) | ⬜ |
| 1 | PPN LPG 3 kg | ✅ live 2026-12-29 | [PR 75](https://github.com/abuashifan/laravel_backend/pull/75) | [PR 53](https://github.com/abuashifan/react_frontend/pull/53) | ⬜ |
| 2 | PPh final UMKM | ✅ live 2026-12-30 | [PR 81](https://github.com/abuashifan/laravel_backend/pull/81) | [PR 58](https://github.com/abuashifan/react_frontend/pull/58) | ⬜ |
| 3 | Pemotongan PPh 23 dan 4(2) | ✅ live 2026-12-30 | [PR 82](https://github.com/abuashifan/laravel_backend/pull/82) | [PR 59](https://github.com/abuashifan/react_frontend/pull/59) | ⬜ |
| 4 | Kalender dan ekspor Coretax | ✅ live 2026-12-30, dinyatakan selesai oleh pemilik produk 2026-12-31. Uji impor di Coretax menyusul | [PR 83](https://github.com/abuashifan/laravel_backend/pull/83), [PR 85](https://github.com/abuashifan/laravel_backend/pull/85) | [PR 60](https://github.com/abuashifan/react_frontend/pull/60), [PR 62](https://github.com/abuashifan/react_frontend/pull/62) | ⬜ |
| 5 | PPh Badan, 25, 29 | ✅ live 2026-12-31 | [PR 86](https://github.com/abuashifan/laravel_backend/pull/86) | [PR 63](https://github.com/abuashifan/react_frontend/pull/63) | ⬜ |
| 6 | PPh 21 | ✅ live 2027-01-01 | [PR 87](https://github.com/abuashifan/laravel_backend/pull/87) | [PR 64](https://github.com/abuashifan/react_frontend/pull/64) | ⬜ |
| - | Panduan Mulai dan tanda "sudah dibayar sebelumnya" | ✅ live 2027-01-02 | [PR 88](https://github.com/abuashifan/laravel_backend/pull/88) | [PR 65](https://github.com/abuashifan/react_frontend/pull/65) | tidak perlu |

## Menunggu pemilik produk

- [x] Langganan Finlite dan semua add-on per tahun (pemilik produk, 2027-01-02)
- [ ] Setelah add-on habis, hitungan bulan baru masih terbaca dan hanya pengisian serta posting yang terkunci. Ikut dikunci atau tidak?
- [ ] Harga dan lama masa coba add-on (Fase 0)
- [ ] Konsultan pajak pemeriksa (Fase 1-6)
- [x] Laporan selisih PPN dan PPh, serta peringatan dan alasan (tidak wajib) bila PKP menjual tanpa PPN: disetujui 2026-12-29
- [ ] Untuk konsultan: omzet PPh agen LPG 3 kg, harga penuh atau hanya selisih di atas HJE (Fase 2)
- [ ] Tagihan jasa di Faktur Pembelian: menunggu pembahasan khusus, **jangan dikerjakan dulu** (Fase 3)
- [x] Tier: semua boleh membeli, tidak ada yang sudah termasuk
- [x] Sasaran LPG: agen dulu, pangkalan tetap didukung

## Fase 0: Fondasi add-on

- [x] Paket `tax` di `plans` dan produk `tax` di area admin (masa coba, langganan, perpanjang, buka kunci)
- [x] `featuresFor()` menggabungkan fitur add-on
- [x] Izin `tax.profile.view` dan `tax.profile.edit` (izin lain ditambah di fase yang memakainya)
- [x] Katalog aturan pajak pusat bertanggal
- [x] Profil pajak perusahaan dan identitas pajak kontak
- [x] Pemetaan akun `tax.*` dan akun di template COA
- [x] Menu Pajak, layar "Aktifkan add-on", bagian add-on di admin
- [x] Tes wajib fase ini, dicoba di browser
- [x] Panduan Mulai untuk client yang berlangganan di tengah atau akhir tahun (diminta pemilik produk 2027-01-02)

## Fase 1: PPN LPG 3 kg

- [x] Kode faktur, pangkalan bukan PKP, dan PMK 53/2025 sudah dicek (2026-12-29)
- [x] Pembulatan PPN LPG: dibulatkan biasa, dua angka di belakang koma (pemilik produk, 2026-12-30), boleh direvisi
- [x] Alur: agen memungut dari pangkalan dan melaporkan di Coretax agen (dipastikan pemilik produk 2026-12-30)
- [ ] Ongkos angkut yang ditagih agen: ikut dasar PPN atau tidak (konsultan)
- [x] Skema `margin_included` pada pajak
- [x] Pajak "PPN LPG 3 kg" di daftar tarif, langsung bisa dipilih di produk
- [x] Jenis PPN sepenuhnya ditentukan produk, tidak lagi dipilih di dokumen atau Pengaturan
- [x] Pajak bawaan per produk dan pajak berbeda per baris
- [x] Harga acuan (HJE) per produk bertanggal
- [x] Penjualan: hitung, jurnal, retur, dan cetakan dengan PPN di dalam harga
- [x] Pembelian: PPN yang tidak dikreditkan masuk persediaan (termasuk perusahaan bukan PKP)
- [x] Laporan PPN dan e-Faktur (kode 05; faktur campuran menjadi dua baris)
- [x] Contoh hitungan lulus sebagai tes, dicoba di browser
- [x] Retur mengurangi laporan PPN Keluaran di bulan barang dikembalikan (live 2026-12-30, backend PR 79, frontend PR 56)
- [x] Retur pembelian mengurangi laporan PPN Masukan di bulan barang dikembalikan (live 2026-12-30, backend PR 80, frontend PR 57)
- [ ] Retur dari Penerimaan Barang bernilai nol, jadi tidak mengurangi utang maupun PPN Masukan bila penerimaannya sudah ditagih sebagian (ditemukan 2026-12-30, menunggu keputusan)
- [ ] DPP di laporan PPN Masukan ikut menghitung barang tanpa PPN bila satu tagihan campuran; PPN-nya sudah benar (ditemukan 2026-12-30, belum dikerjakan)
- [x] Harga sudah termasuk PPN untuk barang ber-PPN biasa (diminta dan disetujui pemilik produk 2026-12-30, live 2026-12-30, backend
  PR 84, frontend PR 61). **Tidak melekat di produk.**
  - Penentunya dokumen: setelah "Kena PPN" dicentang ada pilihan harga belum atau sudah termasuk PPN, satu untuk seluruh dokumen,
    bisa diubah sampai diposting. Berlaku di Penawaran, Pesanan, Faktur Sementara, Faktur Penjualan, Pesanan Pembelian, Faktur Pembelian.
  - Data kontak hanya memberi isian awal ("Harga dan PPN"); kosong berarti belum termasuk. Impor data tidak memakai isian awal ini.
  - PPN = harga x tarif/(100+tarif), dibulatkan biasa ke 2 desimal. Contoh 16.000 tarif 11%: PPN 1.585,59, pendapatan 14.414,41,
    pembeli tetap membayar 16.000. Diskon juga dicatat tanpa PPN.
  - Pilihan ikut ke dokumen berikutnya; retur mengikuti fakturnya. Pembelian: stok dicatat tanpa PPN bila bisa dikreditkan, harga penuh
    bila tidak (bukan PKP, atau LPG 3 kg).
  - LPG 3 kg tidak terpengaruh dan boleh satu faktur dengan LPG 12 kg.
  - Ikut diperbaiki: di faktur yang berisi LPG 3 kg, barang tanpa PPN tidak lagi ikut terhitung sebagai DPP.
- [ ] LPG 3 kg di Finlite Kasir (belum diputuskan apakah pangkalan memakai Kasir)

## Fase 2: PPh final UMKM

- [x] Kelayakan menurut PP 20/2026: berupa peringatan, tidak mengunci
- [x] Omzet bulanan dari akun yang ditandai, ditambah omzet luar
- [x] Hitung, posting, dan setor, dengan penjelasan "Dari Mana Angka Ini?"
- [x] Contoh hitungan lulus sebagai tes, dicoba di browser
- [x] Tanda "Sudah Dibayar Sebelumnya" untuk bulan yang pajaknya sudah dibayar dan dicatat di luar menu Pajak
- [ ] Untuk konsultan: apakah retur penjualan mengurangi omzet (awalnya tidak, bisa diubah pengguna)

## Fase 3: Pemotongan PPh

- [x] Kas Keluar: pilihan pemotongan dan jurnal
- [x] Daftar bukti potong yang kita buat
- [x] Penerimaan Penjualan: PPh dipotong pelanggan, terpisah dari diskon
- [x] Kolom PPh di Rekap Faktur dan Pelunasan
- [x] Setoran per bulan dan jenis
- [x] Contoh hitungan lulus sebagai tes, dicoba di browser
- [ ] Untuk konsultan: dasar PPh 23 sewa, dengan atau tanpa PPN

## Fase 4: Kalender dan Coretax

- [x] Kalender per masa pajak: tenggat, status, dan hari libur 2026-2027 dari data
- [x] Pengingat di Dashboard
- [x] Setoran semua PPh dan tanda sudah lapor di satu layar
- [x] Pemeriksaan kelengkapan data bukti potong
- [x] Diuji otomatis dan dicoba di browser (butir di atas)
- [ ] Hari libur 2028 (setelah SKB-nya terbit)
- [x] Template XML bukti potong (BPPU) dari pemilik produk tersimpan sebagai berkas uji
- [x] Ekspor XML bukti potong unifikasi dengan pemeriksaan data, susunannya diuji terhadap contoh DJP dan dicoba di browser
- [ ] Menyusul, tidak menahan fase ini: berkas diimpor ke Coretax sungguhan (pemilik produk belum bisa mengunggah)

## Fase 5: PPh Badan

- [x] Prasyarat: tutup buku memindahkan laba ke Laba Ditahan (live 2026-12-30, backend PR 85, frontend PR 62)
- [x] Koreksi fiskal per akun (tebakan dari nama akun, bisa diubah, bisa sebagian) dan manual dengan alasan
- [x] Penyusutan fiskal per aset dan kompensasi rugi 5 tahun
- [x] Hitung PPh Badan (umum dan Pasal 31E), kredit pajak, PPh 25, PPh 29, jurnal, dan setoran
- [x] PPh 25 dan PPh 29 di Kalender Pajak, peringatan di tutup buku bila PPh Badan belum diposting
- [x] Kertas kerja Excel untuk konsultan
- [x] Contoh hitungan lulus sebagai tes, dicoba di browser
- [ ] Untuk konsultan: daftar koreksi bawaan dan tebakan kelompok aset. Selama belum diperiksa, layar menyebut angkanya perkiraan
- [ ] Skema PPh di Profil Pajak hanya satu nilai, bukan per tahun. Perusahaan yang pindah dari PPh final ke tarif umum perlu
  menyelesaikan PPh final Desember sebelum mengganti skema (keterbatasan yang diketahui)

## Fase 6: PPh 21

- [x] Tabel TER dan PTKP diambil dari naskah resmi dan diuji (2026-12-30)
- [x] Data karyawan, gaji bulanan (ketik, salin, Excel), dan gaji sebelum memakai Finlite
- [x] Hitung bulanan dan masa terakhir, termasuk harian, bukan pegawai, bonus/THR, dan pajak ditanggung perusahaan
- [x] Jurnal dengan tiga pilihan, setoran, kalender, Excel untuk bukti potong, dan izin khusus data gaji
- [x] Contoh resmi PMK 168/2023 lulus sebagai tes, dicoba di browser dengan Postgres
- [ ] Berkas XML Coretax untuk bukti potong PPh 21 (menunggu template BPMP, BP21, dan BPA1 dari pemilik produk)
- [ ] Untuk konsultan: lihat bagian akhir [rencana fase 6](phase-6-pph-21.md)

## Catatan kemajuan

| Tanggal | Catatan |
|---|---|
| 2027-01-02 | Panduan Mulai dan tanda "Sudah Dibayar Sebelumnya" dikerjakan di backend dan frontend. Dicoba di browser dengan Postgres untuk skema UMKM dan tarif umum, termasuk menandai dan memposting bulan yang sama secara bersamaan. |
| 2027-01-01 | Fase 6 dikerjakan di backend dan frontend. Contoh resmi PMK 168/2023 lulus sebagai tes. Dicoba di browser dengan Postgres: karyawan, gaji, hitungan, Excel, posting dan setoran bersamaan, batal posting, dan kalender. |
| 2026-12-31 | Fase 5 dikerjakan di backend dan frontend. Contoh di rencana dan contoh penjelasan UU PPh lulus sebagai tes. Dicoba di browser dengan Postgres: koreksi, penyusutan, rugi, angsuran, posting, hitung ulang, setoran, pembatalan, dan Excel. |
| 2026-12-31 | Fase 4 dinyatakan selesai atas keputusan pemilik produk. Berkas XML belum pernah diimpor ke Coretax, jadi jangan disebut sudah diterima Coretax. |
| 2026-12-30 | Tutup buku tahunan sekarang membuat jurnal penutup yang memindahkan laba ke Laba Ditahan. Membuka kembali tahun membatalkan jurnalnya. |
| 2026-12-30 | Template BPPU diterima dari pemilik produk. Ekspor XML per bulan dikerjakan di halaman Bukti Potong, dengan pilihan kode objek pajak. Belum pernah diimpor ke Coretax sungguhan. |
| 2026-12-30 | Pembulatan PPN LPG 3 kg diganti dari ke bawah (rupiah penuh) menjadi pembulatan biasa dua angka di belakang koma. |
| 2026-12-30 | Fase 3 live. Fase 4 dikerjakan tanpa ekspor XML: kalender, pengingat, setor dan lapor, serta kelengkapan data. Ekspor menunggu template dari pemilik produk. |
| 2026-12-30 | Fase 3 dikerjakan di backend dan frontend. Kedua contoh di rencana lulus sebagai tes dan dicoba di browser dengan Postgres, termasuk posting, setoran, dan pembatalan bersamaan. |
| 2026-12-30 | Fase 2 dikerjakan di backend dan frontend. Contoh resmi PP 55/2022 (Tuan R) dan PMK 164/2023 (Nyonya L) lulus sebagai tes. Dicoba di browser dengan Postgres, termasuk posting dan setoran bersamaan. |
| 2026-12-30 | Aturan Fase 2-6 dicocokkan dengan naskah resmi. Yang masih "Periksa": pembulatan dan ongkos angkut LPG, retur pada omzet UMKM, PPN dalam dasar PPh 23 sewa, evaluasi tarif konstruksi. Template XML Coretax belum diunduh. |
| 2026-12-29 | Rencana dibuat. Belum ada kode untuk fase mana pun. Rumus PPN LPG dan contoh hitungan LPG diambil dari naskah resmi. |
| 2026-12-29 | Pemilik produk menjawab empat pertanyaan pertama. Tagihan jasa ditunda untuk dibahas khusus. |
| 2026-12-29 | Fase 1 dikerjakan di backend dan frontend, contoh resmi Rp68.001 dan Rp16 lulus sebagai tes. PPN pembelian perusahaan bukan PKP sekarang masuk harga pokok. Belum ada: LPG di Finlite Kasir, dan retur di laporan PPN Keluaran. |
| 2026-12-29 | Fase 0 dikerjakan. Harga paket masih 0. Lama masa coba diisi admin per client karena belum ada lama baku. Tarif di katalog belum diperiksa konsultan dan layarnya mengatakan begitu. |
| 2026-12-29 | Atas permintaan pemilik produk, jenis PPN sekarang melekat di produk. Pilihan jenis di dokumen dan "pajak utama" di Pengaturan dihapus. |
| 2026-12-29 | Laporan selisih PPN dan PPh serta alasan faktur tanpa PPN dikerjakan di backend dan frontend, dicoba di browser. Laporannya di paket inti, di sebelah PPN Keluaran. Diskon tingkat dokumen dari API belum ikut dihitung saat retur; formulir tidak memakai diskon itu, jadi belum berdampak ke pengguna. |
| 2026-12-29 | Retur penjualan masuk laporan PPN Keluaran sebagai baris minus pada tanggal retur. Faktur yang diretur seluruhnya tidak lagi hilang dari laporan dan e-Faktur. Total laporan dicocokkan dengan akun PPN Keluaran di buku besar lewat tes. |
