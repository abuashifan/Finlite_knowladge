# Fase 0: Fondasi add-on

Hasil: client bisa membeli add-on Pajak, menunya muncul, dan aturan pajak tersimpan sebagai data.

## Keadaan kode (diperiksa 2026-12-29)

- `plans` dan `subscriptions` **sudah punya kolom `product`**, dan `SubscriptionService` sudah menerima
  produk (dipakai Kasir dan Gudang). Jadi tidak perlu tabel langganan baru.
- `PlanPermissionResolver::featuresFor()` hanya membaca fitur dari paket akuntansi pemilik. Di sinilah
  fitur add-on digabungkan. Semua rute sudah dijaga `permission:`, jadi tidak perlu middleware baru.
- `ClientUserController::renew()` membatasi produk ke daftar tetap; `tax` harus ditambahkan. Periksa juga
  `unlock`, `cancel`, dan `ClientUserService`.
- `SweepSubscriptionsCommand` hanya memeriksa langganan akuntansi. **Itu harus tetap begitu**: add-on yang
  habis tidak boleh mencabut login.
- Berbeda dari Kasir dan Gudang, add-on ini **tidak** punya database sendiri. Jangan lewat
  `ProductActivationService`; tabelnya ada di database tenant akuntansi.

## Rancangan

1. **Paket**: satu baris `plans` dengan `product = 'tax'`, `code = 'tax'`, `features = ['tax_income']`.
   Harga 0 sampai ditentukan. Semua tier boleh membeli, tidak ada yang otomatis termasuk. Masa coba memakai
   `startTrial` yang sudah ada.
2. **Gerbang**: `featuresFor()` menambahkan fitur dari langganan produk yang terdaftar di
   `config('plan_features.addon_products')` (isinya `['tax']`) bila statusnya aktif atau tenggang. Daftar
   itu perlu supaya fitur paket Kasir/Gudang tidak ikut terbaca. `none` berarti belum beli.
3. **Izin baru** di `config/permissions.php`, dengan preset per role:
   - `tax.view`: baca, tidak digerbangi.
   - `tax.manage`: hitung, posting, setor. Digerbangi `tax_income`.
   - `tax.settings`: profil pajak. Digerbangi `tax_income`.
4. **Katalog aturan pusat** (database pusat, bukan per tenant): `tax_rules` dengan kode, jenis, nilai,
   syarat, tanggal mulai, dan sumber peraturan. Satu perubahan berlaku untuk semua client. Diisi lewat
   migration; layar admin menyusul bila dibutuhkan. Tarif PPN per perusahaan yang sudah ada tidak diubah.
5. **Profil pajak perusahaan** (tenant): bentuk usaha, tahun terdaftar, skema PPh (final 0,5% / umum),
   NITKU, penanda tangan. NPWP sudah ada di profil perusahaan.
6. **Identitas pajak kontak**: `tax_number` sudah ada. Tambah jenis identitas (NPWP/NIK) dan status
   sertifikat konstruksi.
7. **Akun**: tambah pemetaan akun `tax.*` (Utang PPh 21, 23, 4(2), Final, 29; PPh 23 dan 25 Dibayar di
   Muka; Beban PPh Final; Beban PPh Badan) dan akunnya di `config/coa_templates.php`. Perusahaan lama
   memilih akunnya di Pemetaan Akun. Akun **tidak** dibuat diam-diam.
8. **Layar**: menu "Pajak" di Accounting, layar "Aktifkan add-on" bila belum beli (pakai
   `UpgradeLinkBuilder`), dan bagian add-on di halaman client admin mengikuti `PosSubscriptionSection`.

## Yang berbeda dari rancangan saat dikerjakan (2026-12-29)

- Izin memakai bentuk matriks: `tax.profile.view` dan `tax.profile.edit`, menggantikan `tax.view` dan
  `tax.settings`. Izin hitung dan posting dibuat di Fase 2, saat ada yang memakainya. Preset per role tidak
  dibuat karena hak akses sekarang diatur per pengguna.
- Nama kuncinya `plan_features.addons`, bukan `addon_products`.
- Masa coba dimulai admin dari halaman client, dengan lama yang diisi saat itu.
- Kunci pemetaan akun dicari dari nama akun, tidak dari kode, supaya COA lama tidak salah pasang.
- PPh 21 belum ada di katalog aturan; tabelnya diisi di Fase 6.

## Panduan Mulai (2027-01-02)

Menu Pajak > Panduan Mulai, untuk client yang membeli add-on di tengah atau akhir tahun. Pajak dihitung dari pembukuan
setahun, bukan dari tanggal langganan, jadi yang dibutuhkan adalah daftar hal yang belum diisi.

- Statusnya dibaca dari data, tidak dicentang pengguna: beres, perlu dikerjakan, perlu dicek, atau info. Tidak ada langkah
  yang mengunci layar lain.
- Langkahnya mengikuti skema PPh dan izin pengguna: profil, akun pajak, tahun buku, lalu omzet dan bulan yang lewat (UMKM)
  atau angsuran, kredit pajak, rugi, dan koreksi (tarif umum), lalu gaji karyawan.
- Januari sampai April dibuka di tahun lalu bila ada jurnalnya, karena SPT Tahunannya biasanya belum dilaporkan.
- Tahun pajak yang dipilih sekarang sama di semua halaman Pajak.

## Tes wajib

- Tanpa add-on: izin tulis pajak ditolak, termasuk untuk owner. Dengan add-on: terbuka.
- Add-on habis: login tetap bisa, data pajak tetap terbaca, penulisan ditolak.
- Langganan Kasir/Gudang tidak membuka fitur pajak.
- Satu pembelian berlaku di semua perusahaan milik client.
