# Tracker simulasi perusahaan

Status: ⬜ belum · 🔄 dikerjakan · ⏸️ menunggu · ✅ cocok dengan kunci · ⚠️ selesai dengan selisih yang tercatat

| Tahap | Titik periksa | Status | Catatan |
|---|---|---|---|
| Rencana dan kunci jawaban | - | ✅ | Disetujui pemilik produk 2027-01-02 |
| 0. Persiapan | Jam tampil benar | ✅ | Backend `ffe35f9`, frontend `16d3266`. Formulir, nomor dokumen, dan jurnal memakai tanggal simulasi. Kode backend tidak memakai jam Postgres |
| 1. Pendirian | TP1 | ✅ | Semua akun sama dengan kunci. 12 laporan dan semua tab Rekonsiliasi dibaca. Umur pikap menunggu keputusan (temuan 1) |
| 2-3. Triwulan 1 2026 | TP2 | ⚠️ | Backend `8452a35`, frontend `848ce34`. 27 akun sama dengan kunci. PPN Keluaran dan PPN Masukan masing-masing lebih Rp32.725.000, tetapi nilai bersihnya sama (temuan 19). Laba, bank, piutang, persediaan, dan utang pajak cocok. Temuan 20 diperbaiki sebelum lanjut |
| 2-3. Triwulan 2 2026 | TP3 | ⚠️ | Backend `404ca75`, frontend `0cc49ba`. 29 akun sama dengan kunci: laba Rp57.100.000, bank Rp252.215.000, persediaan Rp29.400.000. PPN Keluaran dan PPN Masukan masing-masing lebih Rp61.215.000, tetapi nilai bersihnya sama (temuan 19). Semua tab Rekonsiliasi berselisih Rp0 |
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
| 17 | 7 Jan 2026 | Sedang | Petugas tanpa izin "Konversi" tetap ditawari "Ambil dari Dokumen", lalu ditolak di langkah terakhir dengan pesan bahasa Inggris | Pemilik memberi izin Konversi | |
| 18 | 7 Jan 2026 | Sedang | Tombol "Terima Barang" di Penerimaan Barang tidak menyimpan isian yang baru diubah di layar. Gudang yang dipilih hilang. Dari kode, 13 formulir lain dengan tombol status berisiko sama, belum dicoba | Klik Simpan dulu, baru tombol statusnya | |
| 19 | 31 Jan 2026 | Sedang | PPN Masukan tidak bisa dipindahkan ke PPN Keluaran di akhir bulan. Jurnal Umum menolak kedua akun itu dengan pesan bahasa Inggris, dan tidak ada menu lain untuk melakukannya. Nilai bersihnya benar, tetapi kedua akun terus membesar dan tidak akan nol saat perusahaan ditutup | Tidak ada. Dicatat sebagai selisih yang diketahui | |
| 20 | 31 Mar 2026 | **Berat** | Faktur yang dibuat dari Penerimaan Barang atau Pengiriman Barang kehilangan hubungan dengan dokumen asalnya begitu disimpan atau diposting. Dokumen asalnya terus dianggap belum ditagih dan ditawarkan lagi. Dicoba di data percobaan: penerimaan yang sama bisa ditagih dua kali, dan utang Rp216.450.000 tercatat ganda. Sebelum paket A hanya terjadi bila fakturnya diubah lalu disimpan. Sejak paket A (`5f2d0b3`) selalu terjadi, karena Post menyimpan dulu | Periksa daftar faktur sebelum memakai "Ambil dari Dokumen". Nomor faktur pemasok yang sama tetap ditolak | Sudah live 2027-01-02. Tujuh dokumen mempertahankan hubungannya saat disimpan, dan migrasi menyambungkan lagi dokumen lama yang pasangannya pasti |
| 21 | 16 Mar 2026 | Sedang | Kalender Pajak menagih PPN Februari Rp11.000.000, padahal masih ada kelebihan Rp28.930.000 dari Januari. Catatan kecilnya sudah menyebut kelebihan belum dihitung, tetapi pengguna bisa telanjur menyetor. Di triwulan 2 selisihnya makin besar: Maret Rp10.725.000 dan Mei Rp11.165.000 ditagih padahal masih lebih bayar, dan Juni Rp11.000.000 padahal yang terutang Rp4.510.000. PPN Desember 2025 juga ditandai lewat tenggat, padahal perusahaan baru berdiri Januari 2026 | Hitung kelebihannya sendiri | |
| 22 | 31 Mar 2026 | Sedang | Perkiraan PPh Badan di tengah tahun mengurangi laba tiga bulan dengan penyusutan pajak **setahun penuh** (Rp27.000.000), jadi tampil Rp0. Pada 18 Februari, sebelum penyusutan pertama dicatat, tampil Rp2.304.500. Di akhir tahun hitungannya kembali benar | Jangan pakai angkanya sebelum tahun selesai | |
| 23 | 31 Jan 2026 | Ringan | Rekonsiliasi Bank tidak bisa diselesaikan (selalu Draft), transaksinya harus dicentang satu per satu, dan transaksi baru tidak masuk sebelum "Muat Ulang" ditekan | - | |
| 24 | Jan-Mar 2026 | Ringan | Faktur Belum Lunas menampilkan Terbayar Rp0 dan sisa Rp108.225.000 dari Rp111.000.000 tanpa menyebut retur. Penjualan per Barang tidak dikurangi retur. Kolom Subtotal di Retur Penjualan sudah termasuk PPN, sedangkan Subtotal di bawahnya belum | - | |
| 25 | Jan-Mar 2026 | Ringan | Jurnal penyusutan bertanggal 1, bukan akhir bulan. Petugas Keuangan bisa membaca Kalender Pajak, tetapi tidak bisa mencatat setoran tanpa izin menyetujui pajak. Pemasok yang sudah dipilih di Pesanan Pembelian ditanyakan lagi di dialog. Dialog retur menawarkan "isi manual", padahal retur tidak bisa diisi manual | Setoran pajak dicatat Akuntan | |
| 26 | 1 Apr 2026 | **Berat** | Stok bisa tercatat dua kali. Bila barang pesanan sudah dikirim atau diterima, lalu fakturnya diambil dari **pesanan** (bukan dari pengiriman atau penerimaannya), stok bergerak lagi saat faktur diposting. Dicoba lewat tes di sisi pembelian: pesanan 2 unit menjadi stok 4. Di penjualan aturannya sama menurut kode, dan dialog "Ambil dari Dokumen" menawarkan keduanya. Kesalahan lama, bukan dari paket A atau B | Selalu ambil faktur dari Pengiriman Barang atau Penerimaan Barang | Sudah live 2027-01-02. Pesanan tertutup begitu pengiriman atau penerimaannya dibuat: tidak bisa difaktur langsung dan tidak dibuatkan pengiriman kedua. Barang yang sudah difaktur langsung tidak bisa dikirim atau diterima lagi. Faktur dari Faktur Sementara ikut dicatat di pesanannya |
| 27 | 1 Jul 2026 | Sedang | Hitungan Stok Opname bisa hilang. Angka yang sudah diketik tetapi belum ditekan "Simpan" di barisnya dibuang saat "Tandai Selesai Hitung", tanpa peringatan. Statusnya menjadi "Selesai Dihitung" dengan jumlah fisik kosong, tidak bisa diisi lagi, dan Finalisasi ditolak dengan pesan bahasa Inggris | Tekan Simpan di setiap baris. Bila telanjur, hapus opnamenya lalu hitung ulang | |
| 28 | 1 Jul 2026 | Sedang | Void yang ditolak tidak menampilkan pesan apa pun. Dicoba di bulan terkunci pada Faktur Penjualan dan Pembayaran Lainnya: server menolak dengan benar, tetapi dialognya diam saja. Menurut kode, 15 formulir sama. Jurnal Umum, Saldo Awal, dan Faktur Pembelian sudah menampilkan pesannya | Muat ulang dokumennya, lalu lihat apakah statusnya berubah | |
| 29 | Apr-Jun 2026 | Ringan | Kolom Satuan kosong di Laporan Stok dan Analisis Inventori. Alasan selisih opname tersimpan tetapi tidak tampil setelah selesai dihitung. Layar opname memakai "Generate Lines" dan "lines", dan kertas kerjanya "Finalized". Pesan "Stok tidak mencukupi" tidak menyebut barang dan sisanya. Mengubah Penerimaan Barang menampilkan "berhasil dibuat" | - | |

Penyebab dan cara memperbaikinya: [03-rencana-perbaikan.md](03-rencana-perbaikan.md).

### Dari rencana skill akuntansi AI

Ditambahkan atas permintaan pemilik (2027-01-02). Bukan hasil simulasi, tetapi ikut harus diperbaiki. Rincian, cara kerja, dan
statusnya hanya dicatat di [perbaikan-untuk-skill-ai](../perbaikan-untuk-skill-ai/README.md). Urutan pengerjaan dari atas ke bawah.

| # | Yang belum ada di Finlite | Akibatnya |
|---|---|---|
| S4 | Kolom nomor bukti asli di Faktur Penjualan dan dokumen kas | Nomor nota atau pesanan marketplace hanya bisa ditulis di catatan |
| S5 | Akun Pendapatan Ongkos Kirim di Perdagangan Umum, beserta pemetaannya | Ongkir yang ditagih ke pembeli harus diatur sendiri |
| S6 | Filter nominal di daftar transaksi | Transaksi tidak bisa dicari menurut jumlahnya |
| S2 | Cara agent menyimpan draf dan memposting, dengan tanda dan batasnya | Skill belum bisa mencatat sendiri |
| S3 | Tempat menyimpan bukti transaksi | Bukti tidak bisa dibuka dari transaksinya, dan bukti ganda tidak ketahuan |
| S7 | Tempat pertanyaan agent | Pertanyaan agent ke client tidak tersimpan |
| S8 | Pemasok atau pelanggan di baris Jurnal Umum dan dokumen kas, wajib untuk akun utang dan piutang usaha. Permintaan pemilik, tempatnya di urutan belum diputuskan | Utang dari jurnal tidak masuk kartu pemasok, dan Rekonsiliasi menampilkan selisih |
| S1 | Ongkir pembelian masuk harga pokok. **Tidak berlaku untuk agen gas** | Harga pokok terlalu rendah, dan ongkir dari pemasok tidak bisa ditulis di Faktur Pembelian |

## Uji penolakan

| Perbuatan | Hasil |
|---|---|
| Transaksi Januari 2027 sebelum 2026 ditutup | ✅ Ditolak saat Post |
| Transaksi bertanggal besok | ✅ Ditolak saat Post |
| Nomor faktur pemasok yang sama dua kali | ✅ Ditolak, pesannya menyebut dokumen yang lama |
| Peran Penjualan membuka data gaji | ✅ Ditolak |
| Peran Pemeriksa membuat kontak | ✅ Ditolak |
| Membatalkan dokumen di bulan terkunci | ⚠️ Ditolak, tetapi tanpa pesan (temuan 28) |
| Menjual 200 unit saat stok 85 | ✅ Ditolak saat Post |
| Setoran PPh 21 lebih besar dari utangnya | ✅ Ditolak, pesannya menyebut batasnya |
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
| 2027-01-02 | Triwulan 1 dijalankan dari cadangan sebelum kartu aset, semuanya lewat layar. Kunci memakai akun 1130 Persediaan, yang di Finlite adalah akun induk. Jurnalnya masuk ke akun anak 1131, jadi 1130 di kunci dibaca sebagai jumlah akun anaknya. |
| 2027-01-02 | Pembayaran jasa akuntansi 25 Maret (CP-2026-000009) pertama kali dicatat tanpa potongan PPh 23. Itu salah agent, bukan Finlite. Dokumennya di-void lalu dibuat ulang bertanggal sama (CP-2026-000012). |
| 2027-01-02 | Uji tagihan ganda (temuan 20) dilakukan setelah cadangan TP2, lalu datanya dikembalikan ke TP2. |
| 2027-01-02 | Temuan 20 diperbaiki. Di data TP2, migrasi menyambungkan lagi faktur Januari: pesanan dan penerimaan pembelian menjadi sudah ditagih, pesanan penjualan menjadi sudah difaktur, dan semua saldo akun tetap sama. Alur pesanan sampai faktur dicoba lewat layar di pembelian dan penjualan, lalu datanya dikembalikan ke TP2. |
| 2027-01-02 | Temuan 26 diperbaiki sesuai arahan pemilik: kalau pesanan sudah punya pengiriman atau penerimaan, fakturnya hanya dari dokumen itu. Batasnya: pengiriman yang dibuat terpisah, tanpa mengambil dari pesanan, tidak bisa dikenali sebagai satu transaksi dengan pesanannya. |
| 2027-01-02 | Triwulan 2 dijalankan dari TP2 dengan kode yang memuat perbaikan 20 dan 26. Faktur pembelian April tetap terhubung ke penerimaannya. Retur Pembelian dan Stok Opname pertama kali dipakai, dan jurnalnya sama dengan kunci. |
| 2027-01-02 | Tanda sudah lapor PPN April sempat bertanggal 12 Juni. Itu salah skrip agent, bukan Finlite, dan dibetulkan menjadi 31 Mei lewat tombol Ubah. Tidak ada saldo yang berubah. |
| 2027-01-02 | Uji penolakan dikerjakan setelah cadangan TP3, lalu datanya dikembalikan ke TP3. |
