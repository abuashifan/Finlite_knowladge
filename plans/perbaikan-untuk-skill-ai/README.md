# Rencana perbaikan Finlite untuk skill akuntansi AI

Dibuat 2027-01-02 atas permintaan pemilik produk ("Susun rencana perbaikan", lalu "Simpan di repo Finlite").
**Status: masuk daftar yang harus diperbaiki (2027-01-02). Tiap perbaikan dibahas dulu dengan pemilik sebelum kodenya ditulis.**
Kemajuan tiap perbaikan ada di bagian [Status](#status).

Skill akuntansi AI ada di repo `Accounting_Skill` (`skills/`, peta datanya di `docs/finlite-peta-data.md`). Skill itu
membaca bukti transaksi, menentukan jenisnya, lalu mengisi dokumen Finlite lewat REST API. Saat menyusun skill, ditemukan
beberapa hal yang belum ada di Finlite. Dokumen ini berisi rencana menambalnya.

Semua yang ditulis di sini dibaca dari kode `laravel_backend` dan `react_frontend` cabang `main` per 2 Januari 2027.
Finlite masih tahap pengembangan dan semua transaksinya data uji, jadi perubahan tabel tidak perlu memindahkan data lama.

## Keputusan pemilik produk yang sudah ada

| Tanggal | Keputusan |
|---|---|
| 2027-01-02 | Ongkir pembelian **barang dagangan** masuk harga pokok persediaan, dan Finlite yang diperbaiki. Ongkir pembelian **perlengkapan** (plastik kemasan, ATK) dicatat sebagai beban perlengkapan. |
| 2027-01-02 | Agent boleh menyimpan draf lewat API, dan **boleh juga memposting**, bukan hanya draf. |
| 2027-01-02 | Ongkos kirim **tidak boleh ditambahkan ke harga produk di perusahaan agen gas**. Boleh di perdagangan biasa, manufaktur, dan yayasan. |
| 2027-01-02 | Urutan kerja: 4, 5, 6, lalu 2, 3, 7, 1 tahap A, 1 tahap B. Ongkir paling akhir karena paling berisiko. |
| 2027-01-02 | Baris Jurnal Umum dan pengeluaran kas yang memakai akun utang atau piutang harus bisa diisi pemasok atau pelanggan, supaya masuk buku besar pembantu (perbaikan 8). Untuk akun utang dan piutang **usaha** isiannya **wajib**, sedangkan untuk utang dan piutang **lain-lain tidak wajib**. |
| 2027-01-02 | Perbaikan 8 dikerjakan **langsung setelah paket kecil**, sebelum perbaikan 2. Menggantikan urutan yang tertulis sebelumnya. |
| 2027-01-02 | Tiga perbaikan stok yang ditemukan saat menyusun skill persediaan masuk rencana ini (perbaikan 9, 10, 11). Urutannya masih usulan. |
| 2027-01-02 | Di perusahaan posting otomatis tidak ada dokumen yang tersimpan sebagai draf ([T11](../temuan-skill-ai/README.md)), termasuk kas keluar dari Workspace dan Penerimaan Barang. Penerimaan dan Pengiriman Barang wajib punya gudang di semua mode. |

Keputusan kedua berbeda dengan aturan 1 di [rencana AI agent](../ai-agent/README.md) ("AI tidak pernah menyimpan,
memposting, atau menghapus"). Aturan itu perlu diubah saat rencana ini disetujui. Dokumen ai-agent belum diubah.

## Ringkasan

| # | Perbaikan | Untuk apa | Besar kerja | Risiko |
|---|---|---|---|---|
| 1 | **Ongkir pembelian masuk harga pokok barang** | Harga pokok dan HPP barang dagangan benar | Besar | Tinggi: menyentuh stok, harga rata-rata, dan jurnal |
| 2 | **Agent bisa menyimpan draf dan memposting** | Skill bisa mencatat sendiri, tetap jelas mana buatan agent | Sedang | Sedang: menyangkut izin |
| 3 | **Tempat menyimpan bukti** (foto, PDF) beserta sidik berkasnya | Bukti yang sama tidak dicatat dua kali, bukti bisa dibuka dari transaksinya | Sedang sampai besar | Sedang: butuh tempat simpan berkas berbayar |
| 4 | **Kolom nomor bukti asli** di Faktur Penjualan dan dokumen kas | Nomor nota asli atau nomor pesanan marketplace punya tempat sendiri | Kecil | Rendah |
| 5 | **Akun pendapatan ongkir** | Ongkir yang ditagih ke pembeli tercatat otomatis di akunnya | Kecil | Rendah |
| 6 | **Filter nominal** di daftar transaksi | Agent bisa mencari transaksi dengan nominal tertentu | Kecil | Rendah |
| 7 | **Tempat pertanyaan agent** yang menunggu jawaban klien | Pertanyaan tidak hilang dan bisa dijawab dari Finlite | Sedang | Rendah |
| 8 | **Pemasok atau pelanggan di baris Jurnal Umum dan dokumen kas** yang memakai akun utang atau piutang | Utang atau piutang dari jurnal dan kas ikut masuk buku pembantu dan umur utang/piutang | Sedang | Sedang: menyentuh laporan utang dan piutang |
| 9 | **Retur penjualan saat stok barangnya habis** | Barang yang dikembalikan bisa dicatat, dan HPP-nya berbalik sebesar HPP saat dijual | Kecil | Sedang: menyentuh HPP dan jurnal retur |
| 10 | **Stok opname untuk barang yang stok sistemnya nol** | Barang yang ditemukan saat opname punya nilai yang benar dan tidak ditolak | Kecil sampai sedang | Sedang: menyentuh stok dan jurnal |
| 11 | **Harga pokok tetap benar setelah faktur pembelian dibatalkan atau diubah** | Nilai stok tetap sama dengan buku besar | Sedang | Tinggi: menyentuh harga rata-rata dan jurnal |

Ada satu koreksi untuk peta data skill: Faktur Pembelian saat ini **menolak** baris selain barang stok dan aset tetap
(`PURCHASE_BILL_LINE_CLASSIFICATION_REQUIRED`). Jadi ongkir dari pemasok sekarang tidak bisa ditulis di faktur sama sekali,
dan harus dicatat lewat Pembayaran Lainnya. Kalau pemasok menagih ongkir bersama barang secara kredit, utang ongkirnya belum
tercatat. Perbaikan 1 juga menutup masalah ini.

## Urutan yang disarankan

1. **Paket kecil dulu (perbaikan 4, 5, 6).** Masing-masing kecil, tidak menyentuh stok atau jurnal, dan langsung dipakai
   skill penjualan yang sudah jadi.
2. **Perbaikan 8 (pemasok atau pelanggan di jurnal dan kas).** Tidak menyentuh stok dan HPP. Skill pembelian butuh ini untuk
   perlengkapan yang dibeli kredit lewat Jurnal Umum.
3. **Perbaikan 2 (agent menyimpan dan memposting).** Semua skill butuh ini sebelum dicoba di perusahaan uji.
4. **Perbaikan 9, 10, lalu 11 (nilai stok).** Urutan ini usulan, belum diputuskan pemilik. Ketiganya salah hitung atau
   penolakan yang bisa dialami semua pengguna, bukan hanya agent. Harus selesai sebelum perbaikan 1, karena ongkir membuat harga
   pokok tiap pembelian makin sering berbeda.
5. **Perbaikan 3 (tempat bukti).** Setelah tempat simpan berkas dipilih. Rencana AI agent fase 2 juga butuh ini, jadi
   dikerjakan sekali untuk keduanya.
6. **Perbaikan 7 (pertanyaan agent).**
7. **Perbaikan 1 (ongkir pembelian), tahap A.** Ongkir di faktur pembelian langsung (tanpa Penerimaan Barang). Ditaruh
   belakangan karena paling berisiko, dan skill pembelian (tahap 2) menunggu ini.
8. **Perbaikan 1, tahap B.** Ongkir di faktur dari Penerimaan Barang, ongkir dari jasa kirim terpisah, dan ongkir yang
   datang setelah barang terjual.

Sampai perbaikan 1 selesai, ongkir pembelian dicatat lewat Pembayaran Lainnya.

Kalau ongkir pembelian mau didahulukan, tahap A bisa naik ke nomor 1. Paket kecil tidak bergantung padanya.

Perbaikan dikerjakan sesi coding di lingkungan khusus Finlite, dengan perintah di [PROMPT.md](PROMPT.md).

## Status

| # | Perbaikan | Status |
|---|---|---|
| 4, 5, 6 | Paket kecil | Selesai dan sudah live: [laravel_backend#93](https://github.com/abuashifan/laravel_backend/pull/93), [react_frontend#70](https://github.com/abuashifan/react_frontend/pull/70) |
| T11 | Semua dokumen langsung terposting di mode posting otomatis, dan gudang wajib | Selesai dan sudah live, di PR yang sama dengan paket kecil |
| 8 | Pemasok atau pelanggan di jurnal dan kas | Selesai dikerjakan, menunggu merge: [laravel_backend#94](https://github.com/abuashifan/laravel_backend/pull/94), lalu [react_frontend#71](https://github.com/abuashifan/react_frontend/pull/71) |
| 2 | Agent menyimpan dan memposting | Belum mulai |
| 9 | Retur penjualan saat stok habis | Belum mulai |
| 10 | Stok opname barang berstok nol | Belum mulai |
| 11 | Harga pokok setelah pembelian dibatalkan atau diubah | Belum mulai |
| 3 | Tempat bukti | Belum mulai |
| 7 | Pertanyaan agent | Belum mulai |
| 1A | Ongkir pembelian, faktur langsung | Belum mulai |
| 1B | Ongkir pembelian, sisanya | Belum mulai |

## Pilihan yang perlu diputuskan

| # | Pertanyaan | Saran |
|---|---|---|
| 1 | Ongkir dibagi ke barang menurut apa? | **Menurut nilai barang** (harga setelah diskon). Lebih adil untuk barang murah dan mahal dalam satu nota. Pilihan per faktur tetap disediakan: nilai atau jumlah barang |
| 2 | Agent boleh memposting dokumen apa saja? | **Diputuskan pemilik, 2027-01-02:** semua jenis transaksi, termasuk Jurnal Umum. Agent mengikuti pengaturan perusahaan: di `simple_auto_post` langsung terposting, di `draft_then_post` dan `draft_approve_post` menjadi draf |
| 3 | Ada batas nominal posting agent? | **Diputuskan pemilik, 2027-01-02:** tidak ada. Agent tidak punya aturan posting sendiri, baik batas nominal maupun jenis dokumen |
| 4 | Agent boleh void atau menghapus? | **Tidak.** Void dan hapus tetap oleh orang. Agent cukup memberi tahu kalau ada yang salah |
| 5 | Berkas bukti disimpan di mana? | Penyimpanan berkas di luar server (S3 atau yang sejenis, misalnya Cloudflare R2). Server Render tidak menyimpan berkas setelah deploy. **Ini berbayar**, jadi keputusannya di pemilik |
| 6 | Pertanyaan agent disimpan di Finlite atau di saluran agent (Telegram)? | **Di Finlite**, supaya klien bisa menjawab dari aplikasi dan jawabannya tersimpan bersama transaksinya |
| 7 | Pendapatan ongkir dicatat lewat barang jasa "Ongkos Kirim" atau kolom ongkir khusus di faktur? | **Barang jasa**, yang sudah bisa jalan sekarang. Finlite cukup menambah akun dan pemetaannya |
| 8 | Ongkir yang datang setelah sebagian barang terjual? | Bagian untuk barang yang masih ada **menaikkan harga pokok**, bagian untuk barang yang sudah terjual **langsung ke HPP** (tahap B) |
| 9 | Utang dari Jurnal Umum dilunasi lewat Pembayaran Pemasok? | **Diputuskan pemilik, 2027-01-02:** ya. Utang dan piutang dari jurnal atau kas langsung bisa dipilih di Pembayaran Pembelian dan Penerimaan Penjualan |
| 10 | Barang retur masuk stok dengan harga pokok yang mana? | **Harga pokok saat barang itu dijual**, untuk semua retur. Sekarang memakai rata-rata saat retur, sehingga HPP yang berbalik bisa berbeda dengan HPP yang dulu dicatat |
| 11 | Barang yang ditemukan saat opname padahal stoknya nol dinilai berapa? | **Harga pokok terakhir barang itu**, terisi otomatis dan bisa diganti. Kalau belum pernah ada harganya, wajib diisi orang |
| 12 | Pembelian dibatalkan setelah sebagian barangnya terjual: selisih nilainya ke mana? | HPP yang sudah diposting tidak diubah. Selama masih ada stok, selisihnya **tetap di nilai stok**. Kalau stoknya jadi nol, sisanya **masuk HPP** |
| 13 | Mengurangi utang atau piutang lewat jurnal atau kas harus memilih fakturnya? | **Diputuskan pemilik, 2027-01-02:** ya. Tanpa itu sisa per faktur tidak berubah, dan faktur yang sama bisa terbayar dua kali |

---

## 1. Ongkir pembelian masuk harga pokok barang

**Yang belum ada.** Faktur Pembelian hanya punya baris barang stok dan aset tetap. Harga pokok barang dihitung dari
harga baris setelah diskon. Tidak ada tempat untuk biaya tambahan seperti ongkir, asuransi, atau bongkar muat.

**Usulan.** Faktur Pembelian mendapat bagian baru **Biaya tambahan**. Tiap baris berisi keterangan, jenis (ongkir, asuransi,
bongkar muat, lainnya), dan nominal. Finlite membagi total biaya tambahan ke baris barang stok, menurut nilai atau jumlah.
Di formulir terlihat bagian ongkir tiap barang dan harga pokok per unit yang baru.

Contoh: beli 100 barang Rp1.000.000 dengan ongkir Rp50.000. Harga pokoknya Rp10.500 per barang. Jurnalnya:

| Akun | Debit | Kredit |
|---|---|---|
| Persediaan | 1.050.000 | |
| Utang Usaha | | 1.050.000 |

Ongkir itu baru menjadi beban lewat HPP saat barangnya terjual.

**Tidak berlaku untuk agen gas.** Di perusahaan agen gas, bagian Biaya tambahan tidak ditampilkan dan server juga menolaknya.
Ongkir agen gas tetap dicatat terpisah, tidak pernah masuk harga produk. Jenis usahanya bisa dibaca dari template akun yang dipakai
saat perusahaan dibuat. Di jenis usaha lain fitur ini tersedia:

- **Perdagangan biasa:** seperti contoh di atas.
- **Manufaktur:** ongkir pembelian bahan baku bisa masuk harga bahan bakunya. Finlite baru punya susunan akun manufaktur dan belum
  punya pencatatan produksi, jadi ongkir itu belum bisa mengalir sampai ke harga pokok barang jadi.
- **Yayasan:** untuk barang yang disimpan sebagai stok. Belum ada template akun yayasan, jadi sekarang memakai template lain atau
  Kosong.

**PPN-nya** (ditanyakan pemilik 2027-01-02):

- **Ongkir ditagih pemasok di faktur yang sama:** ikut dasar PPN, karena semua biaya yang diminta penjual termasuk Harga Jual (UU PPN
  Pasal 1 angka 18, lihat [aturan pajak](../modul-pajak/00-aturan-pajak.md)). Di contoh atas PPN Masukannya 11% x Rp1.050.000 =
  Rp115.500.
- **Ongkir dari jasa kirim lain** (tahap B): PPN barang dihitung dari harga barang saja. PPN ongkirnya mengikuti faktur jasa kirim
  itu, karena tarifnya bisa berbeda. Karena itu tiap baris biaya punya PPN sendiri, tidak disalin dari barangnya.
- **Harga pokok tidak berisi PPN** bila PPN-nya dikreditkan. Bila tidak dikreditkan, misalnya perusahaan bukan PKP, PPN barang dan
  PPN ongkir ikut masuk harga pokok.
- **PPN penjualan tidak berubah:** dihitung dari harga jual, tidak dari harga pokok.

**Tahap A**: faktur pembelian langsung, tanpa Penerimaan Barang. **Tahap B**: faktur dari Penerimaan Barang
(barangnya sudah masuk stok duluan), ongkir dari jasa kirim yang menagih terpisah, dan ongkir yang datang setelah sebagian
barang terjual. Tahap B butuh jenis mutasi stok baru yang hanya mengubah nilai, tanpa mengubah jumlah barang. Sampai tahap B
ada, faktur dari Penerimaan Barang yang berisi biaya tambahan ditolak dengan pesan yang jelas.

**Pengaruh ke data dan jurnal lama.** Tidak ada. Kolom baru bernilai nol untuk faktur lama, dan faktur yang sudah diposting
tidak dihitung ulang. Void faktur sudah membalik jurnal dan mutasi stoknya menurut sumber, jadi ongkirnya ikut terbalik.
Retur pembelian keluar dengan harga rata-rata saat itu, yang sudah termasuk ongkir.

**Risiko.** Paling tinggi di rencana ini, karena menyentuh harga rata-rata bergerak dan nilai persediaan di buku besar.
Nilai di kartu stok dan saldo akun persediaan wajib tetap sama. Perlu tes penuh di CI sebelum merge.

## 2. Agent bisa menyimpan draf dan memposting

**Yang sudah ada.** Semua dokumen transaksi punya status draf dan posting. Di mode `simple_auto_post` (bawaan), menyimpan
berarti langsung memposting. Kode sudah punya opsi dalam `suppress_auto_post` yang membuat dokumen tetap draf, tetapi hanya
dipakai impor dan faktur tanpa harga, belum bisa dipilih lewat API. Izin sudah dipisah (lihat, buat, ubah, setujui/posting,
void) dan peran khusus bisa dibuat. Setiap dokumen mencatat `created_by` dan `posted_by`, dan jejak audit mencatat pengguna.

**Yang belum ada.**

- Cara masuk untuk agent. Token sekarang hanya terbit dari login pengguna biasa.
- Pilihan "simpan sebagai draf" lewat API di semua mode.
- Tanda yang jelas bahwa dokumen dibuat atau diposting oleh agent, beserta alasannya.

**Usulan.**

1. **Pengguna agent per perusahaan.** Pemilik membuatnya di Pengaturan. Pengguna ini tidak bisa login lewat layar, hanya
   memakai token API yang diterbitkan pemilik, punya masa berlaku, dan bisa dicabut kapan saja. Hak aksesnya lewat peran
   "Asisten AI" yang bisa diatur seperti peran lain.
2. **Pilihan simpan draf.** Semua endpoint pembuatan dokumen menerima `save_as_draft: true`. Sejak agent
   mengikuti pengaturan posting perusahaan, skill tidak memakainya lagi, jadi dibahas dulu apakah masih diperlukan.
3. **Tanda agent.** Dokumen menyimpan asal pembuatannya (orang, impor, agent). Jejak audit mencatat bahwa pelakunya agent,
   nama skill, tingkat keyakinan, dan bukti yang dipakai. Daftar transaksi bisa disaring "dibuat oleh agent", dan formulir
   menampilkan labelnya.
4. **Koreksi.** Dokumen yang salah di-void atau dikembalikan ke draf oleh orang, dengan alur yang sudah ada. Agent tidak
   diberi izin void dan hapus.

**Pengaruh ke data lama.** Tidak ada. Dokumen lama dianggap dibuat orang.

**Risiko.** Token agent yang bocor bisa memposting transaksi. Karena itu token berumur terbatas, bisa dicabut, hanya untuk
satu perusahaan, dan izinnya dibatasi peran.

## 3. Tempat menyimpan bukti

**Yang belum ada.** Finlite tidak menyimpan berkas apa pun selain berkas impor, dan berkas impor ada di disk server. Di Render
disk itu kosong lagi setiap deploy. Cek bukti ganda berdasarkan sidik berkas belum bisa dilakukan di Finlite.

**Usulan.** Tabel lampiran yang bisa ditempelkan ke dokumen mana pun. Saat diunggah, Finlite menghitung sidik berkas (SHA-256).
Kalau sidik yang sama sudah ada, jawaban API menyebut dokumen yang memakainya. Berkas disimpan di penyimpanan luar server
(pilihan 5), dihitung ke kuota penyimpanan paket, dan dihapus mengikuti aturan masa simpan. Formulir dokumen mendapat bagian
Lampiran untuk melihat dan menambah bukti.

**Pengaruh ke data lama.** Tidak ada.

**Risiko.** Foto nota bisa berisi data pribadi. Aturan data pribadi di [rencana AI agent](../ai-agent/00-data-dan-keamanan.md)
berlaku juga di sini.

## 4. Kolom nomor bukti asli

**Yang belum ada.** Faktur Pembelian sudah punya nomor faktur pemasok (`vendor_invoice_number`, unik per pemasok). Faktur
Penjualan, Penerimaan Lainnya, dan Pembayaran Lainnya belum punya tempat untuk nomor nota asli atau nomor pesanan marketplace.
Sekarang skill menulisnya di catatan.

**Usulan.** Kolom `external_reference` di dokumen-dokumen itu, ikut dicari di kotak pencarian. Kalau nomor yang sama sudah
dipakai untuk pelanggan yang sama, Finlite memberi peringatan yang butuh konfirmasi, tidak menolak.

## 5. Akun pendapatan ongkir

**Yang sudah ada.** Faktur Penjualan bisa berisi barang jasa dengan akun penjualannya sendiri, jadi barang jasa "Ongkos Kirim"
dengan akun pendapatan ongkir sudah bisa dipakai sekarang.

**Yang belum ada.** Pemetaan akun `sales.shipping_revenue` dan akunnya di template Perdagangan Umum. Template itu sudah punya
`6112 Beban Angkut Penjualan`, tetapi belum punya pendapatan ongkir.

**Usulan.** Tambah akun "Pendapatan Ongkos Kirim" di template, pemetaan `sales.shipping_revenue`, dan barang jasa
"Ongkos Kirim" saat perusahaan baru memilih template Perdagangan Umum. Perusahaan yang sudah ada menambah akun dan barang
jasanya sendiri di Master Data. Pemetaannya tidak tampil di Pengaturan, karena faktur memakai akun di barang jasanya.

Apakah ongkir yang ditagih ke pembeli ikut omzet PPh final dan kena PPN masih ditanyakan ke konsultan pajak. Perbaikan ini
tidak menunggu jawaban itu.

## 6. Filter nominal

**Yang belum ada.** Daftar transaksi bisa disaring menurut kata, status, dan tanggal, tetapi tidak menurut nominal.

**Usulan.** Filter `amount_min` dan `amount_max` di aturan daftar bersama, memakai kolom total tiap dokumen. Di layar
daftar, filter ini bisa ditambahkan ke panel filter yang sudah ada.

## 7. Tempat pertanyaan agent

**Yang belum ada.** Saat bukti kurang jelas, agent perlu bertanya ke klien. Pertanyaan itu sekarang tidak tersimpan di
Finlite.

**Usulan.** Daftar "Pertanyaan dari asisten" per perusahaan. Tiap pertanyaan menunjuk bukti atau draf yang ditanyakan, berisi
pilihan jawaban bila ada, dan berstatus menunggu, terjawab, atau batal. Klien menjawab dari Finlite, lalu agent membaca
jawabannya lewat API dan melanjutkan pencatatan.

## 8. Pemasok atau pelanggan di Jurnal Umum dan dokumen kas

Diminta pemilik produk, 2027-01-02: baris Jurnal Umum atau pengeluaran kas yang memakai akun utang atau piutang harus bisa
diisi pemasok atau pelanggan, supaya masuk buku besar pembantu.

**Yang sekarang.**

- Baris Jurnal Umum (`journal_entry_lines`) tidak punya kolom pemasok atau pelanggan.
- Pembayaran Lainnya dan Penerimaan Lainnya punya satu kontak di kepala dokumen, tetapi barisnya tidak.
- Buku pembantu utang, umur utang, dan daftar tagihan terbuka hanya dibentuk dari dokumen pembelian (faktur, pembayaran,
  uang muka, retur). Buku pembantu piutang sama, dari dokumen penjualan. Jurnal Umum dan dokumen kas tidak ikut dibaca.
- Jurnal Umum **menolak** akun yang dipetakan sebagai Akun Utang dan Akun Piutang, dengan pesan bahasa Inggris (dicek ulang di kode
  2027-01-02). Akun persediaan, uang muka, perantara penerimaan barang, dan PPN ditolak dengan aturan yang sama.
- Pembayaran Lainnya dan Penerimaan Lainnya **menerima** akun itu tanpa pemeriksaan. Akibatnya saldo akun di buku besar bisa berbeda
  dari jumlah buku pembantu, dan bedanya baru terlihat di rekonsiliasi utang/piutang.

**Usulan.**

1. Akun utang dan piutang ditandai sebagai **akun kontrol**. Tandanya terpasang otomatis untuk akun di pemetaan Akun Utang dan
   Akun Piutang, serta akun utang/piutang yang dipakai dokumen, dan bisa diatur di bagan akun.
2. Baris Jurnal Umum, Pembayaran Lainnya, dan Penerimaan Lainnya mendapat kolom **Pemasok/Pelanggan**. Di dokumen kas, isinya
   otomatis mengikuti kontak di kepala dokumen dan bisa diganti per baris.
3. Baris yang memakai akun kontrol **wajib** diisi: pemasok untuk akun utang, pelanggan untuk akun piutang. Tanpa itu dokumen
   ditolak dengan pesan yang jelas.
4. Baris itu ikut masuk buku pembantu, saldo per pemasok atau pelanggan, umur utang/piutang, dan rekonsiliasi. Jurnal buatan
   sistem dari faktur, pembayaran, dan retur tidak dibaca dua kali.
5. Di formulir, kolom Pemasok/Pelanggan muncul saat akun yang dipilih adalah akun kontrol.

**Pengaruh ke data lama.** Baris lama tanpa pemasok atau pelanggan tidak ditolak, hanya ditampilkan di daftar periksa "akun
kontrol tanpa pihak" supaya bisa dilengkapi. Aturan wajib hanya berlaku untuk dokumen baru dan saat dokumen diubah.

**Untuk skill.** Perlengkapan yang dibeli kredit lewat Jurnal Umum akan muncul di utang per pemasok.

## 9. Retur penjualan saat stok barangnya habis

Ditemukan saat menyusun skill persediaan, 2027-01-02. Begitu juga perbaikan 10 dan 11.

**Yang sekarang.** Barang yang dikembalikan pelanggan dinilai dengan harga pokok rata-rata saat itu. Kalau stok barang itu sudah
habis, harga rata-ratanya 0. Akibatnya jurnal HPP bernilai nol dan Finlite menolak returnya dengan pesan yang tidak menjelaskan
sebabnya. Kalau dalam satu retur ada barang lain yang stoknya masih ada, retur diterima, tetapi barang yang habis tadi masuk stok
tanpa nilai dan HPP-nya tidak berbalik.

Contoh: stok gula 10, harga pokok Rp15.000, terjual semua. Pelanggan mengembalikan 2. Seharusnya stok bertambah 2 senilai Rp30.000
dan HPP berkurang Rp30.000. Sekarang returnya ditolak.

**Usulan.** Barang retur dinilai dengan harga pokok saat barang itu dijual, dibaca dari mutasi stok penjualan asalnya.

**Pengaruh ke data lama.** Tidak ada. Retur yang sudah diposting tidak dihitung ulang.

**Risiko.** HPP yang berbalik berubah dari rata-rata saat retur menjadi harga saat dijual (pilihan 10).

## 10. Stok opname untuk barang yang stok sistemnya nol

**Yang sekarang.** Kalau hitungan fisik lebih banyak dari stok sistem, kelebihannya dinilai dengan harga rata-rata, dan itu 0
kalau stok sistemnya nol. Opname ditolak bila semua barang lebihnya seperti itu, atau barangnya masuk tanpa nilai bila bercampur
dengan barang lain. Barang yang belum pernah punya stok di gudang itu tidak muncul di daftar hitung, dan tidak bisa ditambahkan.

**Usulan.**

1. Daftar hitung bisa ditambah barang secara manual.
2. Baris yang stok sistemnya nol mendapat kolom **Harga pokok**, terisi otomatis dari harga pokok terakhir barang itu dan bisa
   diganti.
3. Kalau harganya tetap kosong, finalisasi ditolak dengan pesan yang menyebut nama barangnya.

**Pengaruh ke data lama.** Tidak ada. Opname yang sudah final tidak diubah.

**Risiko.** Harga yang diisi orang bisa salah ketik. Nilai selisihnya sudah terlihat di kertas kerja sebelum difinalkan.

## 11. Harga pokok setelah faktur pembelian dibatalkan atau diubah

**Yang sekarang.** Saat faktur pembelian yang sudah diposting dibatalkan, barangnya dikeluarkan dari stok dengan harga rata-rata
saat ini, sedangkan jurnalnya dibatalkan sebesar harga beli aslinya. Nilai stok lalu berbeda dengan buku besar, dan HPP penjualan
berikutnya ikut salah. Mengubah faktur yang sudah diposting punya masalah yang sama, karena faktur lamanya dibatalkan dulu.

Contoh: beli 10 x Rp1.000, lalu 10 x Rp2.000. Pembelian pertama dibatalkan.

| | Sisa barang | Nilai | Harga pokok rata-rata |
|---|---|---|---|
| Seharusnya, dan di buku besar | 10 | 20.000 | 2.000 |
| Saldo stok sekarang | 10 | 15.000 | 1.500 |

**Usulan.** Barang yang dibatalkan keluar dengan harga saat barang itu masuk. HPP yang sudah diposting tidak diubah; selisih yang
tersisa mengikuti pilihan 12. Aturan yang sama berlaku untuk pembatalan semua mutasi barang masuk: Penerimaan Barang, retur
penjualan, penyesuaian stok tambah, dan opname lebih.

**Pengaruh ke data lama.** Pembatalan lama tidak dihitung ulang otomatis. Saldo yang sudah terlanjur berbeda ditampilkan dulu
sebagai daftar (barang, gudang, selisih), lalu pemilik memutuskan apakah dibetulkan.

**Jangan memakai perintah `inventory:rebuild-stock-balances` untuk membetulkannya.** Perintah itu menghitung ulang nilai barang keluar
di kartu stok, tetapi jurnal HPP-nya tidak ikut berubah. Contoh di atas dengan 5 barang sudah terjual: setelah perintah itu saldo stok
menjadi Rp10.000, sedangkan buku besar Rp12.500.

**Risiko.** Menyentuh harga rata-rata dan jurnal. Perlu tes penuh di CI sebelum merge.

## Cek ulang kode (2027-01-02, backend `404ca75`, frontend `0cc49ba`)

Isi rencana masih sesuai dengan kode. Tambahan yang ditemukan:

- **4.** Pesanan Penjualan sudah punya nomor PO pelanggan (`customer_po_number`) dan ikut dicari. Faktur Penjualan, Penerimaan
  Lainnya, Pembayaran Lainnya, dan Penerimaan Penjualan belum punya kolom seperti itu. Formulir layar juga belum punya cara umum
  untuk peringatan yang butuh konfirmasi, jadi bagian itu harus dibuat.
- **5.** Template Agen Gas sudah punya akun 4130 Pendapatan Jasa Antar. Di Perdagangan Umum kode 4130 masih kosong, jadi bisa
  dipakai. Kunci pemetaannya belum ada di kedua template.
- **6.** Kolom nominalnya `grand_total` di faktur dan `amount` di dokumen kas. Jurnal Umum menyimpan nilainya di baris, jadi perlu
  cara sendiri.
- **1.** Perbaikan temuan simulasi 20 dan 26 mengubah `VendorBillService` setelah rencana ini ditulis. Nomor barisnya bisa bergeser.

---

## Rincian teknis

Bagian ini untuk yang mengerjakan kodenya.

### 1. Biaya tambahan pembelian

Titik kode yang terlibat:

- `app/Modules/Purchase/Services/PurchaseCalculationService.php`: `calculateDocument()`. Sudah ada preseden yang mirip: PPN
  tidak dapat dikreditkan ditambahkan ke `subtotal_after_discount` baris (`withTaxInCost`), sehingga stok, jurnal, dan retur
  ikut membacanya.
- `app/Shared/Costing/NetUnitCost.php`: harga pokok per unit = nilai baris setelah diskon dokumen / jumlah.
- `app/Modules/Inventory/Services/InventoryPurchaseIntegrationService.php`: `createPurchaseInFromVendorBill()` memakai
  `NetUnitCost`. `createPurchaseInFromGoodsReceipt()` menilai stok dari harga Pesanan Pembelian.
- `app/Modules/Purchase/Services/VendorBillService.php`: `billDebitJournalLines()` mengelompokkan debit per akun persediaan,
  interim (bila dari Penerimaan Barang), atau kliring aset tetap. `withDraftPurchaseExpenseSnapshots()` menolak baris non-stok.
- `app/Modules/Inventory/Services/AverageCostService.php`: rata-rata bergerak, tidak perlu diubah untuk tahap A.

Tahap A:

- Migrasi tenant: tabel `vendor_bill_charges` (`vendor_bill_id`, `description`, `charge_type`, `amount`, `tax_id`,
  `tax_rate`, `tax_amount`, `sort_order`); kolom `vendor_bills.charge_allocation_method` (`value`|`quantity`, default
  `value`) dan `vendor_bills.charges_total` (default 0); kolom `vendor_bill_lines.allocated_charge_amount` (default 0).
- Perhitungan: setelah diskon dokumen, total biaya dibagi ke baris stok saja (bukan aset tetap), sisa pembulatan ke baris
  terakhir. `allocated_charge_amount` ditambahkan ke nilai yang dibaca `NetUnitCost` dan `billDebitJournalLines`. PPN atas
  ongkir masuk `tax_total` seperti PPN barang. `grand_total` termasuk biaya.
- Aset tetap: ongkir untuk baris aset tetap lebih tepat masuk harga perolehan aset. Di tahap A, biaya hanya dibagi ke baris
  stok. Faktur yang hanya berisi aset tetap ditolak bila ada biaya tambahan.
- Faktur dengan `goods_receipt_id` atau baris `goods_receipt_line_id` dan `charges_total > 0`: tolak dengan kode
  `PURCHASE_CHARGE_REQUIRES_DIRECT_BILL` sampai tahap B.
- Request: `StoreVendorBillRequest`, `UpdateVendorBillRequest` menerima `charges.*`. Resource faktur mengembalikan biaya dan
  alokasi per baris. Impor faktur pembelian (`VendorBillImportCommitter`) menyusul, tidak wajib di tahap A.
- Frontend: `src/modules/purchase/pages/VendorBillFormPage.tsx`, bagian Biaya tambahan di bawah baris barang, pilihan dasar
  pembagian, dan kolom baca-saja "Ongkir" dan "Harga pokok/unit" per baris. Angka dari jawaban preview backend, bukan dihitung
  di frontend.
- Tes: tambahan di tes Purchase dan Inventory. Nilai kartu stok = saldo akun persediaan; void membalik keduanya; retur
  memakai rata-rata yang sudah termasuk ongkir; PPN tidak dapat dikreditkan dan biaya tambahan bersamaan. Jalankan workflow
  tes penuh di branch sebelum merge (menyentuh jurnal dan stok).

Tahap B:

- Jenis mutasi stok baru yang hanya mengubah nilai (`cost_adjustment`), yang menambah `total_value` tanpa mengubah jumlah.
  Bila stok sisa lebih kecil dari jumlah yang dibeli, bagian untuk barang yang sudah keluar dijurnal ke akun HPP.
- Faktur dari Penerimaan Barang: biaya didebit ke persediaan (bukan interim), dengan mutasi `cost_adjustment`.
- Dokumen "Biaya Tambahan Pembelian" terpisah untuk jasa kirim lain: kontak pemasoknya sendiri (utang ke jasa kirim),
  menunjuk satu atau beberapa faktur pembelian, dan memakai pembagian yang sama.

### 2. Agent menyimpan dan memposting

- `shouldAutoPostOnCreateAccountingWorkflow()` ada di `Sales/Services/Concerns/HandlesSalesDocuments.php`,
  `Purchase/Services/Concerns/HandlesPurchaseDocuments.php` dan `JournalEntryService`. Opsi `suppress_auto_post` sudah
  diterima `SalesInvoiceService::create()` dan `VendorBillService::create()`. Perlu diseragamkan: semua `create()` dokumen
  transaksi menerima opsi yang sama, dan controller meneruskan `save_as_draft` dari request.
- Pembayaran Lainnya dan Penerimaan Lainnya (`CashPaymentService`, `CashReceiptService`) selalu tersimpan sebagai draf dan
  diposting lewat `PATCH .../{id}/post`. Untuk dokumen ini agent memanggil posting terpisah, mengikuti pengaturan posting perusahaan.
- Rute posting memakai izin `*.approve` (misalnya `PATCH /sales/invoices/{id}/post` memakai `sales.invoices.approve`). Di mode
  `simple_auto_post`, pengguna dengan izin `create` saja ikut memposting. Agent mengikuti aturan yang sama dengan
  pengguna lain.
- Pengguna agent: kolom `users.is_agent` (atau tabel `company_agents`), token Sanctum dengan ability baru
  `TokenAbility::AGENT` (di `app/Shared/Auth/TokenAbility.php`) yang lolos `company.access` hanya untuk satu perusahaan,
  `expires_at` wajib. Login biasa menolak pengguna agent. Endpoint: buat agent, terbitkan token, cabut token.
- Asal dokumen: kolom `origin` (`manual`, `import`, `agent`, `pos`) di tabel dokumen transaksi, atau cukup di `metadata` yang
  sudah ada di sebagian tabel. Saran kolom, supaya bisa disaring dan diindeks.
- Jejak audit: `tenant_audit_logs` sudah punya `user_id` dan `metadata`. Tambah `actor_type` (`user`, `agent`, `system`).
  Metadata dari request: `agent_skill`, `agent_confidence`, `attachment_id`.
- Frontend: halaman Pengaturan > Asisten AI (agent, token), label "Dibuat asisten" di formulir, dan filter
  asal di daftar.

### 3. Lampiran

- Tabel tenant `document_attachments`: `attachable_type`, `attachable_id` (boleh kosong sampai ditempelkan), `file_name`,
  `mime_type`, `size_bytes`, `sha256` (diindeks), `disk`, `path`, `uploaded_by`, `source` (`upload`, `agent`), `deleted_at`.
- Endpoint: `POST /api/attachments` (multipart), `GET /api/attachments?sha256=...`, `PATCH /api/attachments/{id}/attach`,
  `GET /api/attachments/{id}/download` (URL bertanda, berumur pendek).
- Disk: `config/filesystems.php` sudah punya disk `s3`, tinggal diisi (S3 atau R2 yang kompatibel). Jangan memakai disk
  `local` di Render.
- Kuota: `app/Shared/Subscription/StorageQuotaService.php` dan `storage:measure` ikut menghitung ukuran lampiran.
- Dipakai bersama [ai-agent fase 2](../ai-agent/phase-2-baca-nota.md).

### 4. Nomor bukti asli

- Migrasi: `external_reference` (string 190, nullable, index) di `sales_invoices`, `cash_receipts`, `cash_payments`.
  `sales_receipts` dicek saat dikerjakan.
- Masukkan ke kolom pencarian daftar (`AppliesListQuery`). Peringatan 409 `requires_confirmation` bila nomor yang sama sudah
  ada untuk kontak yang sama.
- Frontend: satu kolom isian di `SalesInvoiceFormPage.tsx` dan formulir kas.

### 5. Pendapatan ongkir

- `config/account_mappings.php`: kunci `sales.shipping_revenue` (jenis `revenue`, tidak wajib).
- `config/coa_templates.php` template `trading`: akun baru, misalnya `4130 Pendapatan Ongkos Kirim` (kode dipastikan tidak
  bentrok).
- Saat setup perusahaan: barang jasa "Ongkos Kirim" (non-stok) dengan `sales_account_id` ke akun itu.

### 6. Filter nominal

- `app/Shared/Api/AppliesListQuery.php`: filter `amount_min` dan `amount_max`, dengan kolom nominal per model
  (`grand_total`, `amount`, atau `total_amount`), mengikuti pola [list-query-pushdown](../list-query-pushdown/README.md).

### 7. Pertanyaan agent

- Tabel tenant `agent_questions`: `subject_type`, `subject_id`, `question`, `options` (json), `status`, `answer`,
  `asked_by`, `answered_by`, `answered_at`.
- Endpoint: daftar, buat (pengguna agent), jawab (pengguna biasa), batalkan.
- Frontend: kotak "Pertanyaan dari asisten" di Beranda dan halamannya sendiri.

### 8. Pihak di baris akun kontrol

- Migrasi tenant: `chart_of_accounts.subsidiary_type` (null | `payable` | `receivable`), diisi dari pemetaan
  `purchase.accounts_payable`, `sales.accounts_receivable`, dan `ap_account_id`/`ar_account_id` yang sudah dipakai dokumen;
  `contact_id` (nullable, index) di `journal_entry_lines`, `cash_payment_lines`, dan `cash_receipt_lines`.
- `JournalValidationService::validateNoControlAccounts()` sekarang menolak delapan pemetaan. `sales.accounts_receivable` dan
  `purchase.accounts_payable` dikeluarkan dari larangan dan diganti aturan wajib `contact_id`. Enam yang lain tetap ditolak.
- Validasi di `JournalEntryService`, `CashPaymentService`, `CashReceiptService`: baris dengan akun kontrol wajib
  `contact_id`, dan kontaknya harus pemasok (`payable`) atau pelanggan (`receivable`). Kode galat baru, misalnya
  `CONTROL_ACCOUNT_CONTACT_REQUIRED`. Jurnal yang dibuat dokumen kas menyalin `contact_id` baris.
- Buku pembantu: `APSubsidiaryLedgerService::movements()` dan `ARSubsidiaryLedgerService::movements()` sekarang hanya
  menggabungkan dokumen pembelian/penjualan. Tambah sumber dari baris jurnal posted dengan akun kontrol dan `contact_id`, hanya
  untuk jurnal yang `source_type`-nya Jurnal Umum, Pembayaran Lainnya, atau Penerimaan Lainnya, supaya jurnal dari faktur dan
  pembayaran tidak terhitung dua kali. Sama untuk `vendorSummary`, `openBills`, aging (`APAgingService`, `ARAgingService`) dan
  `getSubsidiaryBalance` di layanan rekonsiliasi.
- Frontend: formulir Jurnal Umum dan formulir kas, kolom kontak yang muncul bila akun baris ditandai akun kontrol; kolom tanda
  akun kontrol di bagan akun.
- Aturan wajib diperiksa saat posting juga, dan hanya untuk baris yang ditulis pengguna. Jurnal otomatis dari faktur, pembayaran, gaji,
  dan aset tetap tidak ikut diperiksa. Impor jurnal dan Workspace dicek supaya tidak tertolak tanpa penjelasan.
- Pelunasan: `vendor_payment_lines` dan `sales_receipt_lines` sekarang hanya menunjuk faktur. Bila pilihan 9 memakai Pembayaran
  Pembelian, keduanya perlu cara menunjuk baris jurnal, dan void jurnal ditolak selama sudah ada yang dibayar.
- Tes: jurnal ke akun utang tanpa pemasok ditolak; dengan pemasok, muncul di buku pembantu dan umur utang; rekonsiliasi buku
  besar dan buku pembantu tetap nol selisih; jurnal dari faktur tidak muncul dua kali. Sama untuk piutang.

**Yang akhirnya dibangun (2027-01-02), untuk `docs/finlite-peta-data.md` di repo skill:**

- Baris `POST/PATCH /journals`, `/cash-bank/cash-payments`, dan `/cash-bank/cash-receipts` menerima `contact_id`, `vendor_bill_id`, dan
  `sales_invoice_id`. Di dokumen kas, baris tanpa `contact_id` memakai kontak di kepala dokumen.
- Akun utang/piutang usaha (`subsidiary_type` = `payable`/`receivable`): `contact_id` wajib. Baris yang mengurangi utang wajib
  `vendor_bill_id`, yang mengurangi piutang wajib `sales_invoice_id`. Akun lain tidak wajib. Galat: `CONTROL_ACCOUNT_LINE_INVALID`.
- `GET /accounting/control-accounts` memberi daftar id akunnya. `GET /accounting/control-accounts/open-documents?type=&contact_id=&account_id=`
  memberi faktur yang masih bersisa.
- Baris yang menambah utang/piutang disimpan sebagai `vendor_bills`/`sales_invoices` bertanda `from_journal`, dengan `source_type`
  dan `source_id` dokumen asalnya. Baris yang mengurangi dicatat di `journal_settlements`. Karena itu pelunasan, umur utang, dan void
  memakai jalur faktur yang sudah ada, tanpa penunjuk baru ke baris jurnal.
- Tagihan `from_journal` tidak bisa diubah, dibatalkan, atau diretur sebagai faktur (`DOCUMENT_FROM_JOURNAL`), dan tidak masuk laporan
  pembelian, penjualan, atau pajak. Ubah atau batalkan dari dokumen asalnya.
- Rekap pelunasan punya `via_journal`. Rekonsiliasi AR/AP punya `without_contact`: baris lama tanpa pihak.
- Impor jurnal menolak akun utang/piutang usaha, karena berkasnya belum punya kolom pihak.

### 9. Retur penjualan saat stok habis

- `InventorySalesIntegrationService::createSalesReturnIn()` mengisi `unit_cost` dari `StockBalance.average_cost`.
  `AverageCostService::applyOutgoing()` menolkan `average_cost` saat jumlah menjadi 0, lalu `createReturnJournal()` membuat baris nol
  yang ditolak `JournalValidationService` (`JOURNAL_INVALID`).
- Harga asal: `stock_movement_lines` dari mutasi `sales_out` berstatus `posted` dengan `source_line_type` `sales_invoice_line` atau
  `delivery_order_line` (retur dari faktur yang berasal dari pengiriman: lewat `sales_invoice_lines.delivery_order_line_id`).
  Jenis sumber wajib ikut dicek, karena id baris faktur dan id baris pengiriman bisa sama. `AverageCostService::resolveUnitCostForReturn()`
  sudah ada tetapi belum dipakai, dan belum memeriksa jenis sumbernya.
- Cadangan bila mutasi asal tidak ditemukan: rata-rata saat ini, lalu harga pokok terakhir barang itu di gudang yang sama.
- Barang yang memang berharga pokok 0: mutasi dicatat tanpa jurnal, seperti `createAdjustmentJournal()`.
- Tes: retur setelah stok habis; retur campuran; retur setelah harga rata-rata berubah; retur dari pengiriman; void retur. Nilai kartu
  stok = saldo akun persediaan di semua kasus.

### 10. Opname barang berstok nol

- `StockOpnameService::refreshDifferencesFromCurrentStock()` mengambil `average_cost` dari saldo (0 bila stok 0), dan
  `createStockMovementsFromDifferences()` memakainya sebagai `unit_cost`. `generateLinesFromStockBalance()` hanya membaca barang yang
  punya baris `stock_balances`.
- Endpoint baru `POST /api/inventory/stock-opnames/{id}/lines` (`product_id`, `physical_quantity`, `unit_cost`), status `draft` atau
  `counted`, menolak barang yang sudah ada di daftar.
- `stock_opname_lines.unit_cost_override` (nullable), diterima juga di `PATCH .../lines/{lineId}`. Hanya dipakai saat rata-rata 0 dan
  selisihnya lebih. Nilai awalnya `unit_cost` terakhir yang lebih dari 0 di mutasi barang itu, di gudang yang sama, lalu gudang lain.
- Finalisasi tanpa harga: kode galat baru, misalnya `STOCK_OPNAME_UNIT_COST_REQUIRED`, menyebut barangnya.
- Frontend: tombol tambah barang dan kolom Harga pokok di halaman Stok Opname, serta di kertas kerja.
- Tes: barang lebih berstok 0 dengan dan tanpa riwayat harga; bercampur barang lain; barang yang belum punya saldo; buka kembali dan void.

### 11. Pembatalan mutasi barang masuk

- `StockMovementService::createReversal()` menyalin `unit_cost` asal, tetapi `post()` memanggil `AverageCostService::applyOutgoing()` yang
  menggantinya dengan rata-rata saat ini. Pembalik mutasi **masuk** perlu keluar sebesar `total_cost` asalnya. Pembalik mutasi
  **keluar** sudah memakai harga asal.
- Jurnal: mutasi dari Faktur Pembelian tidak punya jurnal sendiri (jurnalnya di faktur), jadi cukup saldo stok yang mengikuti harga
  asal. Jurnal pembalik mutasi lain sudah dibuat void bersama jurnal asalnya.
- Sisa nilai saat jumlah menjadi 0 (pilihan 12): dijurnal ke akun HPP dan `total_value` dinolkan. Nilai tidak boleh menjadi minus;
  bila itu terjadi selama stok masih ada, perlakukan bagian minusnya sama.
- Jalur yang harus dites: `VendorBillService` void dan edit setelah posting (`reopenToDraft()` lalu `repost()`, termasuk
  `DeferredChecks`), Penerimaan Barang, retur penjualan, penyesuaian tambah, opname lebih.
- Laporan per tanggal (`InventoryValuationService::valuationAsOf()`) menghitung ulang barang keluar menurut urutan tanggal, jadi bisa
  berbeda dengan saldo sekarang. Tentukan dulu angka mana yang dipakai rekonsiliasi sebelum menulis tes.
- Pemeriksaan data lama: bandingkan `stock_balances.total_value` dengan jumlah `total_cost` mutasi posted tanpa pembalik, per barang dan
  gudang. Migrasi `2026_12_28_000002_correct_stock_balances_that_differ_from_movements` memakai jumlah yang sama, tetapi melewati baris
  yang kuantitasnya sudah cocok.
- Tes: contoh di atas; sama dengan sebagian barang sudah terjual; batal sampai stok 0. Nilai saldo stok = kartu stok = saldo akun
  persediaan.
