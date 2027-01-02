# Rencana perbaikan temuan simulasi

Dibuat 2027-01-02 dari temuan tahap 0 dan 1. **Status: paket A dan B sudah di-merge 2027-01-02. C, D, dan E belum.** Status tiap temuan dicatat di
[TRACKER.md](TRACKER.md).

Semua angka di laporan keuangan utama sudah cocok dengan kunci. Yang salah tempat hanya pembagian Arus Kas. Sisanya soal
alur kerja, izin, dan tampilan.

## Ringkasan

| Paket | Isi | Temuan | Bagian |
|---|---|---|---|
| **A. Dokumen dan alur** | Dokumen salah tanggal tidak terkunci, tombol mengikuti mode yang dipilih | 4, 10 | Backend, frontend |
| **B. Aset tetap** | Umur aset, beli aset lewat faktur, kartu aset, arus kas investasi | 1, 2, 5, 7, 14 | Backend, frontend |
| **C. Izin dan Beranda** | Beranda tanpa izin, daftar pilihan kosong | 3, 6, 13, 15 | Backend, frontend |
| **D. Laporan dan bahasa** | Kolom status, transfer kas, urutan Neraca, istilah Inggris | 8, 9, 11, 12 | Backend, frontend |
| **E. Temuan triwulan 1 dan 2** | Hubungan antar dokumen, isian yang hilang, stok ganda, PPN bulanan, perkiraan PPh Badan, opname, void | 17-22, 26-28 | Backend, frontend |
| **F. Untuk skill AI** | Delapan hal yang belum ada di Finlite, termasuk ongkir pembelian | S1-S8 | Lihat [perbaikan-untuk-skill-ai](../perbaikan-untuk-skill-ai/README.md) |

Urutan semula A, B, C, D. Paket E diusulkan didahulukan. Tiap paket menjadi satu PR per repo dan bisa dirilis sendiri. Paket A sampai E tidak
membutuhkan migrasi kolom baru, sedangkan paket F membutuhkannya.

## A. Dokumen dan alur

### Temuan 10: dokumen salah tanggal terkunci

**Penyebab.** Tanggal baru diperiksa saat Post, tidak saat Approve. Setelah di-Approve, dokumen dianggap sama dengan yang sudah
diposting. Hapus, ubah, dan void lalu memeriksa tanggal yang sama dan ikut menolak, padahal belum ada jurnal yang perlu dibalik.
Draf yang belum di-Approve tetap bisa diperbaiki.

**Perbaikan.**

1. Approve memeriksa tanggal dengan aturan yang sama seperti Post, sehingga kesalahan ketahuan saat masih draf.
2. Dokumen yang belum punya jurnal boleh dihapus atau dikembalikan ke draf tanpa pemeriksaan tanggal. Mode "Lock" tetap
   berlaku untuk dokumen yang sudah diposting.
3. Berlaku untuk semua dokumen yang punya Approve lalu Post: Faktur Penjualan, Retur Penjualan, Faktur Pembelian, Retur
   Pembelian, Jurnal Umum, dan Penyesuaian Stok. Keenamnya tidak memeriksa tanggal saat Approve.
4. Saat menyimpan draf bertanggal besok atau di tahun yang belum dibuka, tampilkan peringatan. Simpan tetap boleh.

**Diuji dengan.** Tambahan di `DocumentLifecycleMatrixTest` untuk keenam dokumen: tanggal besok, tahun depan, dan bulan terkunci.
Dokumen yang sudah diposting harus tetap ditolak seperti sekarang.

### Temuan 4: mode "Draft lalu Post" tetap meminta Approve

**Penyebab.** Backend sudah mau memposting langsung dari draf. Layarnya yang selalu menampilkan Approve lebih dulu tanpa
membaca mode perusahaan.

**Perbaikan.**

1. Mode "Draft lalu Post": tombolnya langsung **Post** di keenam dokumen di atas.
2. Mode "Draft → Approve → Post": tetap dua langkah. Backend juga harus menolak Post dari draf untuk faktur dan retur. Saat ini
   hanya Jurnal Umum dan Penyesuaian Stok yang memeriksanya, jadi persetujuan faktur bisa dilewati lewat API (dibaca dari kode,
   belum dicoba).
3. Penawaran, Permintaan, dan Pesanan tidak berubah, karena dokumen itu memang tidak diposting.

## B. Aset tetap

### Temuan 1: umur aset hanya 4, 8, 10, 16, atau 20 tahun

**Penyebab.** Pilihannya disamakan dengan kelompok pajak. Padahal umur menurut pajak sudah dipilih terpisah di menu PPh Badan,
dan hitungannya tidak membaca umur pembukuan.

**Perbaikan.** Umur pembukuan boleh angka bulat 1 sampai 50 tahun, di kartu aset, kategori, dan impor. Beri keterangan: "Umur
menurut pembukuan. Umur menurut pajak diatur di PPh Badan." Aset yang sudah ada tidak berubah.

### Temuan 2: beli aset masuk Arus Kas Operasional

**Penyebab.** Pembayaran faktur dilihat dari akun lawannya, yaitu Hutang Usaha, yang selalu dianggap operasional.

**Perbaikan.** Pembayaran mengikuti isi faktur yang dilunasi. Bagian baris aset beserta PPN-nya masuk Investasi, sisanya tetap
Operasi. Cara membagi per baris faktur sudah ada di Arus Kas per Departemen, jadi dipakai ulang di Arus Kas, Arus Kas
(Langsung), dan per Departemen. Pengembalian uang retur ikut aturan yang sama. Akun perantara aset juga dianggap Investasi.

Jumlah kas masuk, keluar, dan saldo akhir tidak boleh berubah.

**Diuji dengan.** Angka TP1: Operasi **-31.400.000**, Investasi **-186.480.000**, Pendanaan **500.000.000**, bersih
282.120.000. Tambahkan faktur campuran barang dan aset, bayar sebagian, dan jual aset yang untung maupun rugi.

### Temuan 5, 7, dan 14: dari faktur sampai kartu aset

**Penyebab.**

- "Tambah Item" selalu membuka pemilih produk.
- Setelah faktur aset diposting tidak ada petunjuk lanjutannya.
- **Temuan 14, baru dari kode dan belum dicoba.** Dialog Kapitalisasi tidak pernah mengirim baris faktur asalnya, dan contoh isiannya
  (`purchase_bill`) tidak dikenali backend. Akibatnya kartu aset tidak terhubung ke faktur: satu baris faktur bisa dikapitalisasi
  dua kali, dan fakturnya bisa di-void padahal asetnya sudah tercatat.

**Perbaikan.**

1. Faktur Pembelian mendapat tombol **Tambah Aset** di sebelah Tambah Item.
2. Setelah diposting, baris aset menampilkan "Belum menjadi kartu aset" dengan tombol **Buat Kartu Aset**. Nama, kategori,
   tanggal, nilai, dan pemasok terisi sendiri.
3. Kartu itu terhubung ke baris fakturnya. Kolom Source Type dan Source ID dihapus dari layar.
4. Bila kartu aset dibuat manual, sistem menawarkan baris faktur aset yang belum dipakai.
5. Di Daftar Aset, tampilkan pengingat bila masih ada pembelian yang belum menjadi kartu aset, lengkap dengan nilainya.

**Diuji dengan.** Kapitalisasi dua kali ditolak, void faktur yang asetnya aktif ditolak, dan akun 1590 nol setelah semua kartu dibuat.

## C. Izin dan Beranda

### Temuan 3: Beranda gagal dimuat

**Penyebab.** Beranda meminta semua data tanpa melihat izin pengguna, lalu setiap penolakan dianggap kerusakan.

**Perbaikan.** Data hanya diminta bila ada izinnya. Tanpa izin dashboard, Beranda menampilkan sapaan dan jalan pintas ke menu yang
boleh dibuka. Tulisan seperti "Backend belum menyediakan endpoint" diganti kalimat biasa.

### Temuan 6 dan 15: daftar pilihan

**Penyebab.** Daftar pilihan menelan semua kesalahan dan selalu menulis "Tidak ditemukan". Daftar itu juga hanya menampilkan 10
pilihan pertama tanpa memberi tahu masih ada yang lain (temuan 15).

**Perbaikan.**

1. Bedakan "Anda tidak punya izin melihat daftar ini", "Gagal memuat, coba lagi", dan "Tidak ditemukan".
2. Bila pilihan lebih dari 10, tulis "Ketik untuk mencari yang lain" di bawahnya.
3. Yang boleh membuat Faktur Pembelian juga boleh membaca daftar kategori aset, tanpa membuka menu Aset Tetap.

### Temuan 13

Judul grafik diubah menjadi "6 bulan terakhir", sesuai isinya.

## D. Laporan dan bahasa

| Temuan | Perbaikan |
|---|---|
| 8 | Kolom Status di daftar Penerimaan Lainnya. Jurnal Umum juga belum punya kolomnya |
| 9 | Transfer antar rekening sendiri menjadi baris tersendiri, tidak memunculkan peringatan, dan tidak menambah jumlah kas masuk dan keluar. Saldo per rekening tetap menampilkannya |
| 12 | Neraca diurutkan menurut kode akun, judul tidak dobel, dan akun bersaldo nol disembunyikan. PPN Masukan (2140) tetap di Aset |
| 11 | Terjemahkan Kapitalisasi, Rekonsiliasi Aset, Aktivitas Terbaru, dan keterangan jurnal baru. Nama "Fixed Asset Clearing" di template menjadi "Perantara Aset Tetap". Jurnal dan akun yang sudah ada tidak diubah |

## E. Temuan triwulan 1 dan 2

Temuan 20 dan 26 sudah live 2027-01-02. Yang lain masih usulan. Temuan ringan 23-25 dan 29 menyusul di
paket D.

| Temuan | Penyebab | Perbaikan |
|---|---|---|
| 20 | Formulir faktur tidak mengirim hubungan barisnya ke dokumen asal, lalu server mengganti semua baris dengan kiriman itu | Server mempertahankan hubungan baris yang sudah ada, dan formulir ikut mengirimkannya. Semua dokumen yang bisa dibuat dari dokumen lain diperiksa. Faktur yang telanjur terputus perlu dicari dan disambungkan lagi |
| 26 | Faktur tanpa Pengiriman atau Penerimaan di kepalanya selalu menggerakkan stok, walaupun pesanannya sudah dikirim atau diterima | Faktur dari pesanan hanya menggerakkan stok untuk jumlah yang belum dikirim atau diterima. Dialog tidak menawarkan pesanan yang barangnya sudah bergerak, tetapi menawarkan pengiriman atau penerimaannya |
| 18 | Tombol status tidak menyimpan isian layar | Tombol status menyimpan dulu, seperti tombol Post. Dikerjakan **setelah** 20, karena menyimpan lebih sering juga memutus hubungan lebih sering |
| 19, 21 | Akun PPN dilindungi dari jurnal manual, dan kelebihan PPN tidak dibawa ke bulan berikutnya | Kelebihan bulan lalu ikut dihitung di Kalender Pajak, lalu ada tombol untuk menutup PPN satu bulan yang membuat jurnalnya. Bulan sebelum perusahaan mulai mencatat tidak ditagih |
| 22 | Laba sampai hari ini dikurangi penyusutan pajak setahun | Selama tahun berjalan, penyusutan pajak dihitung sampai bulan ini saja |
| 17 | Tombol tampil tanpa melihat izin Konversi | Tombol disembunyikan bila tidak ada izinnya, dan pesannya memakai bahasa Indonesia |
| 27 | Jumlah fisik disimpan per baris, sedangkan tombol "Tandai Selesai Hitung" hanya memeriksa bahwa kotaknya terisi di layar | Tombol itu menyimpan semua baris dulu. Server menolak bila masih ada baris kosong. Opname yang belum difinalisasi bisa dibuka lagi untuk diperbaiki |
| 28 | Lima belas formulir tidak menangani penolakan dari server saat Void | Satu penanganan bersama di dialog Void, sehingga semua formulir menampilkan alasannya |

## Cara memeriksa setiap paket

1. Tes backend untuk area yang diubah, Pint, serta pemeriksaan tipe, lint, dan build frontend.
2. Dicoba di browser pada server simulasi, dengan peran yang mengalami temuannya.
3. TP1 dibaca ulang. Semua angka harus tetap cocok, dan hanya pembagian Arus Kas yang berubah.
4. Merge setelah persetujuan pemilik, lalu CI di `main`.

## Hubungannya dengan simulasi

**Saran: kerjakan A dan B dulu, baru lanjut ke triwulan 1.** Alasannya:

- Dengan umur aset bebas, pikap bisa memakai 5 tahun sesuai skenario. Kunci jawaban tidak perlu diubah.
- Alur Approve dan Post dipakai di hampir semua transaksi berikutnya, jadi lebih berguna menguji alur yang sudah benar.

Simulasi lalu dilanjutkan dari cadangan sebelum kartu aset dibuat, dan commit barunya dicatat di tracker. C dan D bisa menyusul di
antara tahap. Template hak akses tetap dikerjakan setelah semua simulasi selesai.

## Yang perlu diputuskan pemilik

Disetujui 2027-01-02 lewat "Kerjakan paket A dan B": ketiga saran di bawah dipakai.

| # | Pertanyaan | Saran |
|---|---|---|
| 1 | Perbaiki dulu atau lanjut simulasi dulu? | Kerjakan A dan B dulu |
| 2 | Umur aset bebas 1-50 tahun, atau hanya ditambah pilihan 5 tahun? | Bebas 1-50 tahun |
| 3 | Di mode "Draft lalu Post", hilangkan langkah Approve di keenam dokumen? | Ya, sesuai nama modenya |
