# Tracker simulasi perusahaan

Status: ⬜ belum · 🔄 dikerjakan · ⏸️ menunggu · ✅ cocok dengan kunci · ⚠️ selesai dengan selisih yang tercatat

| Tahap | Titik periksa | Status | Catatan |
|---|---|---|---|
| Rencana dan kunci jawaban | - | ✅ | Disetujui pemilik produk 2027-01-02 |
| 0. Persiapan | Jam tampil benar | ✅ | Backend `ffe35f9`, frontend `16d3266`. Formulir, nomor dokumen, dan jurnal memakai tanggal simulasi. Kode backend tidak memakai jam Postgres |
| 1. Pendirian | TP1 | ✅ | Semua akun sama dengan kunci. 12 laporan dan semua tab Rekonsiliasi dibaca. Umur pikap menunggu keputusan (temuan 1) |
| 2-3. Triwulan 1 2026 | TP2 | ⬜ | |
| 2-3. Triwulan 2 2026 | TP3 | ⬜ | |
| 2-3. Triwulan 3 2026 | TP4 | ⬜ | |
| 2-3. Triwulan 4 2026 | TP5 | ⬜ | |
| 4. Tutup tahun 2026 | TP6 | ⬜ | |
| 5. Operasional 2027 | TP7 | ⬜ | |
| 6. Pembubaran | TP8 | ⬜ | |
| 7. Penutupan akhir | TP9 | ⬜ | |
| 8. Toko Simulasi | TP10 | ⬜ | |
| 9. Laporan akhir | - | ⬜ | |

## Temuan

| # | Tanggal simulasi | Tingkat | Temuan | Jalan keluar | Diperbaiki di |
|---|---|---|---|---|---|
| 1 | 6 Jan 2026 | Sedang | Umur aset hanya bisa 4, 8, 10, 16, atau 20 tahun. Skenario memakai pikap 5 tahun | Sementara diisi 4 tahun. Kunci belum diubah | Paket B: backend `da7d87d`, frontend `5f2d0b3`, PR laravel_backend #90 dan react_frontend #67 |
| 2 | 6 Jan 2026 | Sedang | Aset yang dibeli lewat Faktur Pembelian masuk Arus Kas **Operasional**, seharusnya Investasi. Jumlah kas totalnya tetap benar | Tidak ada | Paket B: backend `da7d87d`, frontend `5f2d0b3`, PR laravel_backend #90 dan react_frontend #67 |
| 3 | 6 Jan 2026 | Sedang | Pengguna tanpa izin dashboard disambut kotak merah "Dashboard gagal dimuat" dan tulisan "Backend belum menyediakan endpoint" setiap kali masuk | Beri izin dashboard | |
| 4 | 6 Jan 2026 | Sedang | Mode "Draft lalu Post" dipilih, tetapi Faktur Pembelian tetap harus di-Approve dulu sebelum Post | Klik Approve, lalu Post | Paket A: backend `ac8e5ff`, frontend `5f2d0b3`, PR laravel_backend #90 dan react_frontend #67 |
| 5 | 6 Jan 2026 | Sedang | "Tambah Item" di Faktur Pembelian selalu membuka pemilih produk, jadi baris aset kedua tidak bisa langsung ditambah | Pilih produk apa saja, lalu ubah barisnya menjadi Aset | Paket B: backend `da7d87d`, frontend `5f2d0b3`, PR laravel_backend #90 dan react_frontend #67 |
| 6 | 6 Jan 2026 | Sedang | Petugas Pembelian tanpa izin Aktiva Tetap mendapat daftar kategori aset kosong tanpa penjelasan | Beri izin "Kategori & pengaturan aktiva: Lihat" | |
| 7 | 6 Jan 2026 | Sedang | Setelah faktur aset diposting, tidak ada petunjuk bahwa kartu aset masih harus dibuat dan dikapitalisasi. Nilainya tertahan di akun perantara 1590 | Buat kartu di Daftar Aset, lalu Kapitalisasi | Paket B: backend `da7d87d`, frontend `5f2d0b3`, PR laravel_backend #90 dan react_frontend #67 |
| 8 | 2 Jan 2026 | Ringan | Daftar Penerimaan Lainnya tidak menampilkan status, jadi draf dan yang sudah diposting tidak bisa dibedakan | Buka dokumennya | |
| 9 | 6 Jan 2026 | Ringan | Transfer antar rekening sendiri memunculkan peringatan "Sebagian arus kas belum terklasifikasi" dan ikut menambah jumlah kas masuk dan keluar | Abaikan, hasil bersihnya nol | |
| 10 | 6 Jan 2026 | Sedang | Faktur Pembelian yang salah tanggal (besok atau tahun depan) bisa disimpan dan di-Approve, baru ditolak saat Post. Setelah itu dokumennya tidak bisa diperbaiki, dihapus, maupun dibatalkan sampai tanggalnya lewat atau tahun sebelumnya ditutup | Tidak ada. Dua dokumen uji (VB-2026-000002 dan VB-2027-000001) tertinggal tanpa jurnal dan dihapus nanti saat tanggalnya lewat | Paket A: backend `ac8e5ff`, frontend `5f2d0b3`, PR laravel_backend #90 dan react_frontend #67 |
| 11 | 6 Jan 2026 | Ringan | Masih ada tulisan Inggris atau istilah teknis: dialog Kapitalisasi (Amount, Source Type, Source ID), Rekonsiliasi Aset, akun "Fixed Asset Clearing", isi jurnal, dan Aktivitas Terbaru | - | |
| 12 | 6 Jan 2026 | Ringan | Neraca menaruh PPN Masukan (2140) di antara Bank dan Kendaraan, menampilkan akun bersaldo nol, dan menulis judul "ASET" dua kali | - | |
| 13 | 2 Jan 2026 | Ringan | Judul grafik Arus Kas di Beranda "3 bulan terakhir", tetapi isinya 6 bulan | - | |
| 14 | 6 Jan 2026 | Sedang | Kartu aset tidak terhubung ke baris faktur asalnya, jadi bisa dikapitalisasi dua kali dan fakturnya bisa di-void. **Dari kode, belum dicoba** | - | Paket B: backend `da7d87d`, frontend `5f2d0b3`, PR laravel_backend #90 dan react_frontend #67 |
| 15 | 6 Jan 2026 | Ringan | Daftar pilihan hanya menampilkan 10 pertama tanpa memberi tahu masih ada yang lain | Ketik namanya | |
| 16 | 6 Jan 2026 | Sedang | Aset yang dikapitalisasi dengan Tanggal Mulai Pakai kosong tidak pernah disusutkan, dan tanggalnya tidak bisa diisi lagi. Ditemukan dari kode saat mengerjakan paket B | Isi tanggalnya sebelum kapitalisasi. Dialog Kapitalisasi sekarang memperingatkan, tetapi aset yang telanjur belum bisa dibetulkan | Baru peringatannya |

Penyebab dan cara memperbaikinya: [03-rencana-perbaikan.md](03-rencana-perbaikan.md).

## Uji penolakan

| Perbuatan | Hasil |
|---|---|
| Transaksi Januari 2027 sebelum 2026 ditutup | ✅ Ditolak saat Post |
| Transaksi bertanggal besok | ✅ Ditolak saat Post |
| Nomor faktur pemasok yang sama dua kali | ✅ Ditolak, pesannya menyebut dokumen yang lama |
| Peran Penjualan membuka data gaji | ✅ Ditolak |
| Peran Pemeriksa membuat kontak | ✅ Ditolak |
| Yang lain | ⬜ Di tahap berikutnya |

## Sesudah simulasi selesai

- **Template hak akses per peran** (permintaan pemilik, 2027-01-02): saat mengundang pengguna, pilih peran lalu centangnya terisi.
  Hanya titik awal, bukan aturan, dan tetap bisa diubah bebas. Bahannya lima peran yang dipakai di simulasi ini, termasuk
  temuan 3 dan 6.

## Catatan

| Tanggal | Catatan |
|---|---|
| 2027-01-02 | Rencana, skenario, dan kunci jawaban dibuat. Kunci dihitung dengan skrip di luar Finlite: semua jurnal seimbang, kas tidak pernah minus, dan semua akun nol di akhir. Simulasinya belum dijalankan. |
| 2027-01-02 | Tahap 0 dan 1 dijalankan di server sementara. Petugas lima peran diundang lewat layar Undangan dengan izin berbeda. Semua transaksi dikerjakan lewat layar. |
| 2027-01-02 | Rencana perbaikan 15 temuan ditulis atas permintaan pemilik. Simulasi berhenti di TP1 sampai urutannya diputuskan. |
| 2027-01-02 | Paket A dan B dikerjakan. TP1 dibaca ulang dengan kode baru: Neraca, Neraca Saldo, dan Laba Rugi tetap sama. Arus kas ketiga laporan sekarang Operasional -31.400.000, Investasi -186.480.000, Pendanaan 500.000.000. Alur faktur sampai kartu aset dicoba lewat layar dari cadangan sebelum kartu aset, lalu datanya dikembalikan ke cadangan itu. |
