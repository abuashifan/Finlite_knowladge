# Simulasi perusahaan dari buka sampai tutup, dijalankan AI agent

> **Agent: baca file ini, lalu [01-skenario.md](01-skenario.md), [02-kunci-jawaban.md](02-kunci-jawaban.md), dan
> [TRACKER.md](TRACKER.md).** Status hanya dicatat di TRACKER.
> Perbaikan temuannya direncanakan di [03-rencana-perbaikan.md](03-rencana-perbaikan.md).

Dibuat 2027-01-02 atas permintaan pemilik produk. **Status: tahap 0 dan 1 selesai.**

## Tujuan

AI agent memakai Finlite seperti pengguna sungguhan: mendirikan perusahaan, berjualan, menggaji, membayar pajak, tutup buku,
lalu membubarkan perusahaan. Setiap laporan dicocokkan dengan kunci jawaban yang dihitung **di luar Finlite**.

Yang ingin diketahui:

1. Apakah angka laporan keuangan dan pajak benar dari awal sampai akhir.
2. Apakah semua tahap bisa diselesaikan tanpa jalan buntu.
3. Bagian mana yang membingungkan pengguna atau belum ada.

## Dua perusahaan contoh

| | A. PT Simulasi Niaga | B. Toko Simulasi |
|---|---|---|
| Bentuk | PT, PKP, PPh tarif umum | Orang pribadi, bukan PKP, PPh final 0,5% |
| Umur | 2 Jan 2026 - 31 Des 2027 | 1 Jan - 31 Des 2026 |
| Awal | Baru berdiri, setoran modal | Usaha yang sudah jalan, memakai Saldo Awal |
| Isi | Semua modul, 2 karyawan, aset, PPN, PPh 21/23/4(2)/25/29 | Jual beli tunai dan PPh final |
| Akhir | Pembubaran, semua akun menjadi nol | Toko tutup, sisa uang diambil pemilik |

A dikerjakan dulu dan berisi sekitar 260 jurnal. B pendek dan menguji yang tidak ada di A.

## Tempat menjalankan

**Server sementara di lingkungan kerja agent, bukan aplikasi live.** Alasannya:

- Perusahaan baru mendapat tahun buku sesuai jam server, dan PPh Badan baru bisa diposting setelah tahunnya lewat. Dua tahun
  hanya bisa dilalui bila jamnya bisa dimajukan.
- Jam live tidak boleh diubah, dan data uji yang ada tidak ikut tercampur.

Jam dimajukan dengan `faketime` (sudah dicoba dengan server PHP pada 2027-01-02: jam bisa diganti tanpa menyalakan ulang
server). Kode Finlite tidak diubah. Database memakai Postgres sementara, sama jenisnya dengan live.

| Yang disiapkan | Keterangan |
|---|---|
| Backend dan frontend | Dari `main` terbaru. Catat commit-nya di laporan |
| Jam | Satu berkas jam untuk server PHP dan semua perintah `artisan`. Jam browser disamakan. Hanya boleh maju. Postgres belum dicoba dengan jam ini, jadi periksa di tahap 0 |
| Pekerja antrean dan jadwal harian | Dinyalakan, memakai jam yang sama |
| Langganan | Paket Enterprise dan Add-on Pajak mulai 2 Jan 2026, per tahun |
| Email dan pihak luar | Dimatikan. Tidak ada yang dikirim ke Coretax, bank, atau orang |

## Peran

Agent masuk sebagai orang yang berbeda, supaya izin ikut teruji. Satu agent boleh memainkan semuanya bergantian.

| Peran | Tugas |
|---|---|
| Pemilik | Membuat perusahaan, mengundang pengguna, menyetujui, tutup buku, membubarkan |
| Penjualan | Penawaran sampai faktur, retur, uang muka |
| Pembelian dan gudang | Permintaan sampai faktur pembelian, penerimaan, opname |
| Keuangan | Kas dan bank, pelunasan, setoran pajak, rekonsiliasi |
| Akuntan dan pajak | Jurnal penyesuaian, aset, gaji, pajak, laporan |
| **Pemeriksa** | Mencocokkan laporan dengan kunci. Tidak boleh ikut mengisi transaksi |

Pemeriksa membaca angka langsung dari layar laporan atau berkas Excel, bukan dari catatan agent yang mengisi.

## Aturan untuk agent

1. **Lewat layar dulu.** Kejadian pertama dari setiap jenis transaksi dikerjakan di browser. Ulangannya boleh lewat API.
2. **Tidak menulis ke database langsung**, termasuk untuk memperbaiki kesalahan. Koreksi lewat fitur aplikasi.
3. **Tidak mengubah kode selama simulasi.** Temuan dicatat, lalu diperbaiki sesudahnya dengan persetujuan pemilik.
4. **Tidak menyesuaikan kunci supaya cocok.** Bila kuncinya yang salah, catat alasannya dan minta persetujuan.
5. **Berhenti di titik periksa** bila ada selisih Rp1 atau lebih. Cari sebabnya sebelum jam dimajukan, karena kesalahan kecil akan
   terbawa ke semua bulan berikutnya. Bila sebabnya celah Finlite, catat, pakai jalan keluar, lalu lanjut.
6. **Setiap langkah dicatat** di buku kejadian: nomor, tanggal simulasi, peran, menu, isian, nomor dokumen, hasil. Dengan ini
   pekerjaan bisa dilanjutkan bila agent terputus.
7. **Cadangan database** dibuat di setiap titik periksa, supaya bisa diulang dari situ.
8. Nama, NIK, dan NPWP semuanya karangan dan diberi tanda "SIMULASI".
9. Bila ragu soal aturan pajak, tulis "belum pasti" dan jangan menebak.

## Tahap

Jam dimajukan per bulan. Setiap akhir tahap ada titik periksa (TP).

| Tahap | Tanggal simulasi | Isi | Titik periksa |
|---|---|---|---|
| 0. Persiapan | - | Server, jam, akun, langganan, buku kejadian | Jam tampil benar di aplikasi |
| 1. Pendirian | 2-6 Jan 2026 | Panduan awal, akun, pajak, pengguna, kontak, produk, modal, sewa, aset | **TP1**: neraca awal |
| 2. Operasional 2026 | Jan-Des 2026 | Beli, jual, retur, uang muka, diskon, opname, gaji, kas kecil, jasa | **TP2-TP5**: tiap akhir triwulan |
| 3. Rutin tiap bulan | Tiap akhir bulan | Penyesuaian sewa, penyusutan, gaji, PPN, setoran, rekonsiliasi bank, tutup bulan | Saldo bank dan PPN bulan itu |
| 4. Tutup tahun 2026 | 2 Jan 2027 | PPh Badan, tutup buku, laporan lengkap, SPT | **TP6**: semua laporan 2026 |
| 5. Operasional 2027 | Jan-Jun 2027 | Usaha berjalan, PPh 29, dividen, angsuran PPh 25 | **TP7**: akhir Juni |
| 6. Pembubaran | Jul-Des 2027 | Obral, karyawan berhenti, jual aset, tagih dan bayar semua | **TP8**: hanya tersisa kas dan modal |
| 7. Penutupan akhir | 3 Jan 2028 | PPh Badan terakhir, bagi sisa harta, tutup buku, ekspor arsip, hapus perusahaan | **TP9**: semua akun nol |
| 8. Toko Simulasi | Jan-Des 2026 | Skenario B, di server yang dimulai ulang | **TP10** |
| 9. Laporan | - | Temuan, selisih, dan saran | Pemilik memutuskan perbaikan |

### Urutan tutup tahun

Urutannya penting, karena transaksi 2027 ditolak sebelum 2026 ditutup:

1. Majukan jam ke Januari tahun berikutnya. Jangan membuat transaksi baru dulu.
2. Pastikan semua dokumen Desember sudah diposting dan bulan Desember sudah disesuaikan.
3. Periksa koreksi fiskal dan penyusutan pajak, lalu posting PPh Badan.
4. Cocokkan laporan, simpan Excel, lalu tutup buku.
5. Cocokkan lagi: laba tahun itu pindah ke Laba Ditahan, sedangkan Laba Rugi tahun itu tetap terbaca.

### Urutan pembubaran

1. Keputusan pemegang saham 1 Juli 2027 dicatat sebagai dokumen, tanpa jurnal.
2. Habiskan stok, tagih semua piutang, bayar semua utang.
3. Hentikan karyawan: hitungan PPh 21 bulan terakhir, pesangon, kelebihan potong.
4. Jual aset tetap beserta PPN-nya.
5. Setor semua pajak, lalu hitung PPh Badan tahun terakhir.
6. Bagikan sisa uang: modal dulu, selebihnya laba.
7. Tutup buku, pastikan semua akun nol, ekspor semua laporan, baru hapus perusahaan.

Langkah hukum di luar Finlite (akta, pengumuman, pencabutan PKP, penghapusan NPWP) hanya dicatat sebagai daftar.
**Periksa:** aturan UU Perseroan Terbatas dan tata cara pencabutannya belum dicocokkan dengan naskah resmi.

## Laporan yang diperiksa

| Kelompok | Laporan |
|---|---|
| Keuangan | Neraca, Laba Rugi, Arus Kas, Arus Kas (Langsung), Perubahan Ekuitas, Laba Ditahan, Neraca Saldo, Buku Besar, versi multi-periode |
| Kas | Pendapatan Basis Kas, Jembatan Akrual ke Kas, Uang Masuk per Periode Faktur, Mutasi Rekening |
| Penjualan dan pembelian | Ringkasan, per pelanggan, per pemasok, per barang, umur piutang dan utang, rekap pelunasan |
| Persediaan dan aset | Laporan Stok, Analisis Inventori, Kertas Kerja Opname, Daftar Aset, Penyusutan, Pelepasan |
| Pencocokan | Rekonsiliasi piutang, utang, persediaan, penerimaan barang, uang muka, dan aset terhadap buku besar |
| PPN | PPN Keluaran, PPN Masukan, Selisih PPN dan PPh, Ekspor E-Faktur |
| PPh | PPh 21 (bulanan dan setahun), Bukti Potong 23 dan 4(2) beserta XML, PPh Badan dan kertas kerja Excel, PPh 25/29, PPh Final UMKM |
| Kalender | Tenggat setor dan lapor, status, dan pengingat setiap bulan |

Aturan silang yang harus selalu benar, di setiap titik periksa:

- Aset = utang + modal, dan total debit = total kredit.
- Perubahan kas di Arus Kas = selisih saldo Kas dan Bank di Neraca.
- Akun perantara (Penerimaan Barang, perantara aset, uang muka) nol setelah dokumennya lengkap.
- Umur piutang, umur utang, dan nilai stok = saldo akunnya di buku besar.
- PPN di laporan = saldo akun PPN sebelum dipindahkan. Yang berbeda harus bisa dijelaskan.
- Laba Rugi yang sama muncul di Laba Ditahan dan kertas kerja PPh Badan.

## Uji penolakan

Sesekali agent sengaja berbuat salah. Aplikasi harus menolak atau memperingatkan dengan kalimat yang dimengerti.

| Perbuatan | Harapan |
|---|---|
| Transaksi Januari 2027 sebelum 2026 ditutup | Ditolak |
| Mengubah atau membatalkan dokumen di bulan yang sudah dikunci | Ditolak |
| Posting dokumen yang sama dua kali, juga dari dua browser | Hanya satu yang berhasil |
| Nomor faktur pemasok yang sama dipakai dua kali | Sesuai aturan yang berlaku, dengan pesan jelas |
| Menjual melebihi stok | Ditolak atau diperingatkan |
| Setoran pajak lebih besar dari utangnya | Ditolak |
| Peran Penjualan membuka data gaji | Tidak bisa |
| Mengisi pajak setelah Add-on habis | Terbaca, tetapi tidak bisa mengisi |
| Posting PPh Badan sebelum tahunnya selesai | Ditolak |

## Celah yang sudah terlihat dari kode

Belum diuji. Simulasi memastikan benar atau tidaknya.

| # | Dugaan | Akibat di simulasi |
|---|---|---|
| 1 | Tidak ada fitur pembubaran perusahaan | Dikerjakan dengan transaksi biasa dan Jurnal Umum |
| 2 | Pelepasan aset tidak menghitung PPN, dan laporan PPN Keluaran hanya membaca faktur penjualan | PPN Rp12.100.000 dijurnal manual dan tidak muncul di laporan Agustus 2027 |
| 3 | PPh Badan tahun terakhir baru bisa diposting setelah 31 Desember | Perusahaan yang bubar di tengah tahun harus menunggu |
| 4 | Angsuran PPh 25 sejak SPT dilaporkan hanya satu angka untuk sisa tahun | Jul-Des 2027 mungkin tampil kurang setor, padahal dianggap sudah disetujui nihil |
| 5 | Langganan dan Add-on harus aktif saat menghitung pajak tahun terakhir | Client yang sudah tutup tetap perlu memperpanjang setahun |
| 6 | Data perusahaan yang dihapus hilang permanen setelah 30 hari | Pembukuan wajib disimpan 10 tahun (UU KUP Pasal 28), jadi client harus diingatkan mengekspor dulu |
| 7 | Kelebihan PPh 21 hanya mengurangi bulan berikutnya | Setelah karyawan habis, pengembaliannya dicatat manual |
| 8 | Pesangon tidak dihitung di menu PPh 21 | Dicatat lewat Pembayaran Lainnya |

## Hasil yang diserahkan

1. **Laporan simulasi**: lulus atau tidak per titik periksa, dengan angka Finlite di sebelah angka kunci.
2. **Daftar temuan**: langkah mengulang, tangkapan layar, akibat, dan tingkatnya.
3. **Paket laporan** 2026 dan 2027 dalam Excel, seperti yang akan diterima pemilik usaha dan konsultan.
4. Catatan pengalaman: langkah yang membingungkan, istilah yang sulit, dan jumlah langkah per pekerjaan.

| Tingkat temuan | Contoh |
|---|---|
| Berat | Angka laporan atau pajak salah, data hilang, tidak bisa lanjut |
| Sedang | Ada jalan keluar, tetapi pengguna biasa tidak akan menemukannya |
| Ringan | Tulisan, tata letak, atau langkah yang bisa dipersingkat |

Simulasi **selesai** bila TP1-TP10 cocok, atau setiap selisihnya punya penyebab yang tercatat.

## Batas

- Kunci pajak memakai aturan yang ada di Finlite. Konsultan pajak belum memeriksanya, jadi hasil "cocok" berarti Finlite
  menghitung sesuai aturan yang kita pahami, bukan jaminan benar di kantor pajak.
- Tidak menguji server live, Coretax, Finlite Kasir, Gudang, Workspace, dan LPG 3 kg.
- Tagihan jasa di Faktur Pembelian masih ditunda, jadi biaya jasa dicatat lewat Pembayaran Lainnya.
- Simulasi ini tidak membutuhkan fitur [AI agent di dalam Finlite](../ai-agent/README.md). Kunci jawabannya bisa dipakai
  lagi sebagai soal uji fitur itu.

## Perintah untuk memulai

> Jalankan simulasi perusahaan di `plans/simulasi-perusahaan`. Mulai dari tahap yang belum selesai di TRACKER. Patuhi aturan
> untuk agent, berhenti di setiap titik periksa, dan jangan mengubah kode. Laporkan hasil titik periksa dan temuannya kepada
> saya sebelum lanjut ke tahap berikutnya.
