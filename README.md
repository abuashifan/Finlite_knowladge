# Finlite Knowledge

Dokumentasi perencanaan dan knowledge base untuk project Finlite ERP.

## Struktur

```
Finlite_knowladge/
  reference/      ← Pengetahuan lengkap aplikasi — MULAI DI SINI
  plans/          ← Dokumen perencanaan implementasi + riwayat keputusan
  reviews/        ← Catatan review + data uji (reviews/test-data/)
  tutorials/      ← Panduan langkah-demi-langkah untuk pengguna
```

## Reference — mulai di sini

**[reference/](reference/README.md)** berisi pengetahuan lengkap backend + frontend,
disusun supaya **agent AI baru tidak perlu memindai seluruh folder project**.

| File | Isi |
|---|---|
| `00-mulai-di-sini.md` | orientasi, angka kunci, aturan yang paling sering dilanggar, cara menjalankan |
| `01-arsitektur.md` | multi-tenancy (satu database per perusahaan), kontrak API, siklus dokumen |
| `02-backend.md` | 18 modul, 429 endpoint, `app/Shared/`, konvensi service & test |
| `03-frontend.md` | 15 modul, 145 halaman, memory router, shell tab, state, form |
| `04-komponen-reusable.md` | katalog 37 komponen bersama + pola halaman standar |
| `05-role-permission-guard.md` | 8 role, 240 permission, guard rute & UI |
| `06-penyimpanan-tenant.md` | di mana data akuntansi tiap perusahaan benar-benar disimpan, kenapa dulu hilang tiap deploy, schema Postgres per tenant |

**[reference/peraturan/](reference/peraturan/README.md)** berisi database peraturan pajak dan akuntansi (UU, PP,
Perpres, PMK, peraturan Dirjen Pajak) dari JDIH Kemenkeu, untuk modul pajak dan sistem konsultan.

Plus mirror peta direktori (`backend-directory-tree.md`, `struktur_frontend.md`) —
**mirror, bukan sumber kebenaran**; sumbernya di `laravel_backend/docs/` &
`frontend/docs/`. Aturan sinkronisasi ada di `reference/README.md`.

## Tutorials

Panduan langkah-demi-langkah untuk pengguna dan admin aplikasi.

| File | Isi |
|---|---|
| [`tutorial-hapus-dan-restore-perusahaan.md`](tutorials/tutorial-hapus-dan-restore-perusahaan.md) | Menghapus perusahaan (client) dan memulihkannya (super admin): soft delete vs purge, masa pemulihan 30 hari, aturan kuota, `companies:sweep-deleted`, pemecahan masalah |
| [`tutorial-import.md`](tutorials/tutorial-import.md) | Impor master data & transaksi dari `.xlsx`/CSV |
| [`tutorial-pengecekan-subscription-tiers.md`](tutorials/tutorial-pengecekan-subscription-tiers.md) | Memeriksa & menegakkan fitur berdasarkan tier langganan |

## Data uji

Berkas siap-impor untuk pengujian manual, dengan README yang menjelaskan asumsi
dan hasil yang diharapkan.

| Folder | Isi |
|---|---|
| [`reviews/test-data/test-c-saldo-awal/`](reviews/test-data/test-c-saldo-awal/README.md) | Test C: saldo awal dan aset tetap awal untuk template COA Perdagangan Umum (2 berkas `.xlsx` + skrip pembuatnya) |

## Plans

- **[Perbaikan untuk skill akuntansi AI](plans/perbaikan-untuk-skill-ai/README.md)**: sebelas perbaikan supaya skill di repo `Accounting_Skill` bisa jalan penuh (ongkir pembelian masuk harga pokok, agent menyimpan dan memposting, pemasok/pelanggan di jurnal, nilai stok, lampiran bukti, dan lainnya). Usulan, menunggu dibahas.
- **[Sistem Konsultan](plans/konsultan-pajak/README.md)**: Finlite sebagai konsultan pajak, keuangan, dan akuntansi. Baru database peraturannya; menunggu keputusan soal izin konsultan dan tahap pertama.
- **[Laravel Modularization](plans/laravel-modularization/README.md)** — Rencana detail refactoring backend Laravel ke arsitektur modular (`app/Shared/` + `app/Modules/`), 9 fase (0–8), mapping file eksplisit per fase, dirancang untuk dieksekusi lintas sesi. ✅ SELESAI 2026-07-08. **Mulai dari `plans/laravel-modularization/README.md` (index + progress ledger).**
  - `plans/laravel-modularization-plan.md` — versi ringkas lama (deprecated, digantikan folder di atas).
- **[List Query Pushdown](plans/list-query-pushdown/README.md)** — Memindahkan search/filter/sort/paginate dari memori PHP ke query builder untuk **32 endpoint daftar**. ✅ SELESAI 2026-08-07, 8 fase (0–7). Sebelumnya tiap request daftar menghidrasi seluruh tabel lalu memotong satu halaman di PHP; pada 3000 jurnal itu 723 ms dan 20 MB **untuk setiap permintaan**, termasuk yang cuma minta satu halaman. Sesudahnya satu halaman 25 baris berbiaya 17 ms dan 0 MB tambahan — ~42× lebih cepat, dan memorinya tidak lagi tumbuh mengikuti besar tabel. Ikut memperbaiki empat bug filter yang ditemukan di jalan (`customer_id`/`vendor_id` diabaikan, pencarian relasi tidak pernah jalan, filter status void, status comma-separated). **Lanjutannya:** [List Filters Frontend](plans/list-filters-frontend/README.md). **Mulai dari `plans/list-query-pushdown/README.md`.**
- **[List Filters Frontend](plans/list-filters-frontend/README.md)** — Membuat filter halaman daftar berlaku ke **seluruh data**, bukan hanya 25 baris yang sedang tampil. Lanjutan langsung dari List Query Pushdown: backend sudah menerima `status`/`date_from`/`date_to`, frontend belum mengirimnya. Audit 2026-08-07 memetakan 22 halaman jadi tiga kelompok — 5 sudah benar, 8 belum punya UI filter tanggal, dan **9 menyaring di browser** sehingga mencentang "Posted" tidak menampilkan dokumen posted di halaman lain. ✅ SELESAI 2026-08-08, 5 fase (0–4), murni frontend, tanpa perubahan backend. Fase 4 menyeragamkan fitur **Aktif/Nonaktif** di 9 halaman master data ke format `KontakListPage` — audit menemukan sembilan bentuk berbeda, dan Produk bahkan tidak bisa mengubah status sama sekali dari daftar. Ikut membawa temuan lain: `CoaListPage` diam-diam membatasi diri ke 100 akun tanpa UI paginasi. **Mulai dari `plans/list-filters-frontend/README.md`.**
- **[Budget Module](plans/budget-module/README.md)** — Menghidupkan modul anggaran yang sudah ada, bukan membangunnya dari nol. Backend lengkap dan teruji (16 endpoint, `BudgetFlowTest` 6 lulus), dan peringatan over-budget di form jurnal sudah berfungsi — tapi frontend-nya tidak pernah dijalankan dengan data nyata. Empat cacat terverifikasi: `budgetApi` satu-satunya service yang meng-unwrap respons dua kali sehingga **seluruh layar anggaran selalu kosong**; modul tidak punya entri menu sama sekali sehingga tidak bisa dijangkau user; tombol "Ajukan Anggaran" menuju rute yang tidak ada; dan catatan penolakan tidak pernah tampil karena frontend menunggu status `rejected` yang tidak pernah ditulis backend. ✅ SELESAI 2026-08-09, 4 fase (0–3), hampir seluruhnya frontend — satu-satunya perubahan backend adalah melebarkan permission tolak jadi `budgets.approve_head|budgets.approve_finance`, dikunci test baru yang terbukti gagal tanpa perbaikannya. **Keputusan terbuka:** scoping "dept hanya melihat pengajuan sendiri" (gap-12 §5) tidak bisa dikerjakan — tidak ada kolom yang menghubungkan user ke departemen. **Belum diverifikasi manual di browser** (backend tidak berjalan saat pengerjaan). **Mulai dari `plans/budget-module/README.md`.**
- **[Skema Tier Langganan](plans/subscription-tiers/README.md)** — Menerapkan skema tier berlangganan yang diserahkan pemilik produk 2026-08-11 (Basic/Pro/Enterprise/Custom + add-on user) ke dalam aplikasi; **halaman harga sengaja di luar cakupan**. Fase 0 ✅ SELESAI 2026-08-11: angka tier disesuaikan, tier Enterprise ditambahkan, dan add-on "user tambahan" dibangun sebagai `users.extra_users` — dibeli per client dan berlaku penuh di **setiap** perusahaannya (keputusan eksplisit pemilik produk; alternatif per-perusahaan ditawarkan dan ditolak). Ikut menghapus duplikasi hitungan batas user antara layar admin dan penegakannya. **Temuan yang membentuk sisa rencana:** ~28 flag fitur di skema itu **tidak ditegakkan di mana pun** — kolom `plans.features` dan keempat `plans.can_use_*` sudah ada sejak Mei tapi tidak dibaca satu baris kode pun, sehingga semua client hari ini mendapat semua fitur; dan sebagian besar flag itu (`api`, `marketplace_integration`, `pos_integration`, `user_permission: advanced`) menandai fitur yang **belum dibangun**. Fase 1 ✅ SELESAI 2026-08-11: rancangannya **diganti total** lebih dulu — audit rute menemukan **421 dari 441 rute API sudah dijaga `permission:` (95,5%)**, sehingga middleware `feature:` yang direncanakan berarti mendirikan gerbang kedua di sebelah gerbang yang sudah ada. Penggantinya menyisipkan lapis paket ke corong permission, dan itu yang dibangun: **nol rute disentuh, nol middleware baru, nol perubahan frontend**. Paket dievaluasi **sebelum** jalan pintas `*` supaya owner pun terikat — kalau tidak, gerbangnya tampak bekerja saat diuji dengan role staff lalu bocor total pada orang yang paling sering memakainya. Saklarnya sengaja **mati** di fase ini, jadi netral secara perilaku.

Fase 2 ✅ SELESAI 2026-08-12: `plans.features` diisi peta tier yang disetujui dan saklar **`PLAN_FEATURES_ENFORCE` dinyalakan** — inilah fase yang benar-benar mengubah perilaku aplikasi. Editor role (modul Access) menampilkan izin di luar paket **terkunci, bukan disembunyikan**, dan tombol "Minta Upgrade" (tautan WhatsApp berisi pesan otomatis) muncul di tiga tempat: layar penolakan fitur, editor role, dan (tambahan di luar rancangan awal) satu jaring pengaman global di interceptor axios frontend yang menangkap **setiap** respons `FEATURE_NOT_IN_PLAN` di aplikasi tanpa menyentuh ~80 pemanggil toast yang sudah ada. Koreksi fakta yang ditemukan saat eksekusi: kunci `audit.view` yang disebut rancangan sebagai gerbang jejak audit ternyata **tidak dipakai satu rute pun** (`grep` atas `app/` kosong) — rute yang benar-benar hidup (`GET /access/audit`) dijaga `access.audit.view`, namespace berbeda; peta diperbaiki menggerbangi kunci yang benar. Audit data dev sebelum menyalakan saklar menemukan client Pro yang sudah memakai dimensi departemen/proyek (fitur Enterprise) di dua perusahaannya — dinaikkan ke Enterprise dulu (persetujuan pemilik produk) sebelum saklar dinyalakan, mengikuti urutan peluncuran yang sudah ditulis rancangan sendiri. 19 test lama sempat gagal massal saat saklar pertama kali dinyalakan (`UserFactory` tidak menyetel `plan_id` → jatuh ke Free tanpa fitur apa pun) — diperbaiki dengan mengunci `PLAN_FEATURES_ENFORCE=false` di `phpunit.xml`, persis solusi yang sudah diantisipasi rancangan §8. 19 test baru ditambahkan (1215 total, 0 gagal).

Fase 3 ✅ SELESAI 2026-08-12: `subscriptions` dipindah dari per-perusahaan ke per-client (`user_id`, satu baris per periode, harga terkunci saat langganan dimulai), lengkap dengan `SubscriptionService` (subscribe/renew/cancel/unlock), kunci penuh di titik login setelah tenggang 7 hari, command `subscriptions:sweep --dry-run` (mencabut token kedaluwarsa + daftar H-14), area admin (tab Siklus Langganan, daftar jatuh tempo), dan badge peringatan di topbar aplikasi client. Keputusan yang diambil di tempat rancangan tidak eksplisit: client yang **belum pernah** di-subscribe (`state: none`) sengaja **tidak** diperlakukan sama dengan kedaluwarsa — kalau iya, migrasi langsung mengunci setiap client yang sudah ada hari ini tanpa peringatan. Konsekuensinya: kunci login baru benar-benar berlaku setelah admin memanggil `subscribe()` untuk seorang client; backfill massal ke client lama adalah keputusan operasional terpisah, belum dikerjakan. Turut memperbaiki satu rute mati (`MyCompaniesController`, tidak terdaftar di rute mana pun) yang masih mengasumsikan langganan per-perusahaan. 34 test baru (1249 total, 0 gagal).

Fase 5 ✅ SELESAI 2026-08-12 (dikerjakan **sebelum** Fase 4, sesuai prasyarat yang ditulis rancangan sendiri): menutup kebocoran berkas tenant test — 14 GB/8.168 berkas dihapus (dari 53 GB terukur 2026-08-11; sempat naik lagi sepanjang sesi sampai ditutup). Ditemukan bahwa ~110 dari ~117 titik kebocoran menjangkau lewat hanya **lima base class test** (`JournalTestCase`, `SalesTestCase`, `PurchaseTestCase`, `MasterDataTestCase`, `BudgetTestCase`), jadi diperbaiki di sana. Deviasi dari rancangan: mekanisme "redirect ke direktori sementara" diganti registrasi-cleanup langsung (`TestCase::registerTenantFile()`) — tidak ada satu pun test yang sebenarnya membaca config path yang disarankan rancangan, jadi membuatnya benar-benar berlaku sama besar pekerjaannya dengan alternatif yang dipilih. Guard anti-regresi dibangun sebagai **PHPUnit extension** (event akhir suite, bukan test biasa) yang menggagalkan build (`exit(1)`) kalau ada berkas bocor baru — dipilih karena PHPUnit tidak menjamin urutan eksekusi antar test class.

Fase 4 ✅ SELESAI 2026-08-12: kuota penyimpanan per tier (Basic 1GB, Pro 2GB, Enterprise 5GB, Custom manual) menggantikan `max_transactions_per_month` yang dibuang — diukur dari ukuran berkas sqlite tenant + berkas impor, ditegakkan sekali di titik yang bisa melonjak (sebelum unggahan impor diterima), bukan tiap request; `storage:measure` mengukur harian. Deviasi dari rancangan: cakupan sweep masa-simpan impor dipersempit ke status `failed` saja — diverifikasi modul Imports masih "Fase 0" (commit-nya sendiri melempar "belum tersedia", cancel menghapus seketika bukan menandai `cancelled`), jadi status `committed` yang diasumsikan rancangan belum benar-benar ada. 22 test baru. Suite penuh setelah Fase 4+5: **1271 test, 0 gagal.**

**Kelima fase rencana skema tier sekarang selesai.**

Dua sumbunya sengaja **tidak dilebur**: paket mengikat semua orang termasuk owner, permission hanya mengatur user tambahan. Ikut membawa dua koreksi fakta: role kustom per perusahaan **sudah ada** (tabel `roles`, override allow/deny per orang), dan ekspor Excel/PDF + impor data **sama sekali tidak ada** di backend maupun frontend padahal skema menandainya `true` di semua tier. **Mulai dari `plans/subscription-tiers/README.md`.**
- **[Modul Pajak](plans/modul-pajak/README.md)** — Add-on pajak penghasilan (PPh final UMKM, pemotongan PPh 23 dan 4(2), PPh 21, PPh Badan, ekspor Coretax) dan PPN LPG 3 kg. Status per fase di [TRACKER](plans/modul-pajak/TRACKER.md); belum ada kode yang ditulis.
- **[AI agent](plans/ai-agent/README.md)**: asisten di dalam Finlite untuk tanya data, baca nota, dan menyiapkan isian. Usulan, menunggu keputusan pemilik produk; belum ada kode.
- **[Simulasi perusahaan](plans/simulasi-perusahaan/README.md)**: AI agent menjalankan perusahaan contoh dari pendirian sampai pembubaran, lengkap dengan kunci jawaban laporan keuangan dan pajak. Tahap 0 dan 1 selesai, 15 temuan menunggu perbaikan.
- **[Data Import](plans/data-import/README.md)** — Membangun impor `.xlsx`/CSV untuk **tiga modul transaksi** (faktur penjualan, pembelian, jurnal umum) plus master data. Lahir dari audit skema tier: `data_import` ditandai fitur Pro padahal **impor tidak ada sama sekali** di aplikasi — nol rute impor, nol pustaka pembaca berkas, dan `opening_import` ternyata cuma nilai `source_type` pada jurnal saldo awal. Pemilik produk menegaskan ini **jalur operasional harian**, bukan migrasi sekali jalan: *"ratusan customer tetap per hari"*. Konsekuensinya antrean, idempotensi, pratinjau, dan pelaporan galat per baris jadi wajib. **Temuan terbesar:** `app/Jobs/` belum ada sama sekali — impor transaksi akan jadi beban asinkron pertama di aplikasi ini, dan ranjau utamanya adalah **koneksi tenant di dalam job** (job berjalan di luar request, jadi `EnsureCompanyAccess` tidak pernah mengikat koneksi; kebocoran antar-job berarti data perusahaan A masuk ke database B). 6 fase (0–5), sengaja dimulai dari master data karena ia menguji mesin tanpa menyentuh buku besar. **Mulai dari `plans/data-import/README.md`.**
- **[Reports Expansion](plans/reports-expansion/README.md)** — Implementasi visi laporan `design-I2` (nav shell sudah ada; mengisi ~91 laporan yang belum ada sesuai Prioritas A→B→C), 14 fase (0–13) dengan fase backend disertakan, dirancang untuk dieksekusi lintas sesi per fase. **Mulai dari `plans/reports-expansion/README.md` (index + progress ledger), lalu `00-conventions.md`.**
