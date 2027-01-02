# Temuan saat menyusun skill akuntansi AI

Dibuat 2 Januari 2027 atas permintaan pemilik produk. **Ini daftar temuan, bukan daftar perbaikan.** Sebagian atau semuanya bisa
saja aturan yang memang sengaja dibuat dari awal. Tiap temuan diakhiri pertanyaan untuk memastikannya, kecuali yang sudah
diputuskan pemilik: **T11, urgent**.

- **Asalnya:** ditemukan saat menyusun skill jurnal, rekonsiliasi bank, dan tutup bulan (tahap 5) di repo
  [accounting_skill](https://github.com/abuashifan/accounting_skill/blob/main/skills/README.md).
- **Cara memeriksanya:** membaca kode dan tes `laravel_backend` cabang `main` (`404ca75`) beserta dokumen di `docs/`-nya, dan
  dokumen di repo ini. Belum dicoba di aplikasinya, dan `react_frontend` tidak dibaca untuk daftar ini.
- **Skill mengikuti perilaku Finlite yang sekarang**, seperti tertulis di tiap temuan.
- Hal yang sudah disetujui untuk dikerjakan ada di [rencana perbaikan](../perbaikan-untuk-skill-ai/README.md), terpisah dari daftar ini.

## Ringkasan

"Tanda disengaja" adalah apa yang tertulis di dokumen atau tes Finlite, bukan kesimpulan.

| # | Temuan | Tanda disengaja | Keputusan pemilik |
|---|---|---|---|
| **T11** | **URGENT:** Pembayaran Lainnya, Penerimaan Lainnya, dan Transfer Bank tidak ikut posting otomatis | Alasannya tidak ditemukan tertulis | **2 Jan 2027: harus langsung terposting.** Selesai dikerjakan, menunggu merge |
| T1 | Rekonsiliasi Bank selalu berstatus draf | Sebagian | |
| T2 | Penyusutan bulan yang sudah ditutup tidak diposting menyusul | Sebagian | |
| T3 | Dokumen yang sudah dicentang di Rekonsiliasi Bank bisa dibatalkan | Tidak ditemukan | |
| T4 | Dokumen kas menerima akun utang, piutang, persediaan, uang muka, dan PPN | Sebagian | |
| T5 | Tutup bulan hanya memeriksa pengaturan | Ada | |
| T6 | Transaksi tahun baru ditolak sampai tahun lama ditutup | Ada, dengan tes | |
| T7 | Template Perdagangan Umum berisi akun dasar saja | Sebagian | |
| T8 | Mode `draft_approve_post` tidak menahan dokumen kas | Sebagian | |
| T9 | Jadwal penyusutan tetap setelah sebagian aset dilepas | Dokumen rancangan menulis cara lain | |
| T10 | Jurnal Umum menolak akun utang, piutang, dan akun berbuku pembantu lain | Ada, dengan tes | |
| T12 | Jurnal Umum langsung terposting walau persetujuan diwajibkan di `simple_auto_post` | Tidak ditemukan | |

Nomor di [peta data skill](https://github.com/abuashifan/accounting_skill/blob/main/docs/finlite-peta-data.md): T1 sampai T9 = 21 sampai
29, T11 = 30, T12 = 31. T10 berkaitan dengan nomor 12.

## T11. URGENT: dokumen kas tidak ikut posting otomatis

**Diputuskan pemilik, 2 Januari 2027:** perilaku ini salah. Pembayaran Lainnya, Penerimaan Lainnya, dan Transfer Bank harus langsung
terposting bila perusahaannya memakai posting otomatis.

- **Yang terjadi sekarang:** di perusahaan dengan mode `simple_auto_post`, ketiga dokumen itu tetap tersimpan sebagai draf. Jurnalnya baru
  ada setelah posting dipanggil terpisah (`PATCH /api/cash-bank/.../{id}/post`). Akibatnya uang yang keluar, masuk, atau dipindahkan
  belum tercatat di buku besar sampai ada yang menekan posting.
- **Yang diharapkan:** mengikuti pengaturan perusahaan seperti dokumen lain. Di `simple_auto_post` tanpa kewajiban persetujuan, menyimpan
  berarti langsung terposting. Di `draft_then_post`, `draft_approve_post`, atau saat `approval_enabled` menyala, tetap draf.

**Status 2 Januari 2027: selesai dikerjakan, menunggu merge** ([laravel_backend#93](https://github.com/abuashifan/laravel_backend/pull/93),
[react_frontend#70](https://github.com/abuashifan/react_frontend/pull/70)). Yang berubah, termasuk tambahan dari pemilik:

- Pembayaran Lainnya, Penerimaan Lainnya, dan Transfer Bank langsung terposting saat disimpan. Bila postingnya ditolak (misalnya
  periodenya terkunci), dokumennya tidak tersimpan sama sekali, jadi tidak ada draf yang tertinggal.
- Kas keluar dari Workspace langsung terposting saat QC disetujui. QC hanya bisa dibuka lagi setelah kas keluarnya dibatalkan (void).
- Penerimaan Barang langsung diterima saat disimpan, sama seperti Pengiriman Barang.
- Penerimaan dan Pengiriman Barang **wajib punya gudang di semua mode** bila berisi barang berstok. `from-purchase-order` dan
  `from-sales-order` menerima `warehouse_id`; tanpa itu dipakai gudang di baris pesanan, dan kalau kosong juga ditolak
  `WAREHOUSE_REQUIRED`.
- Mutasi Stok yang diinput manual langsung terposting, sama seperti Penyesuaian Stok.
- Draf yang sudah ada tidak berubah dan perlu diposting sendiri.
- Tidak termasuk: Stok Opname (butuh hitung fisik dulu) dan Rekonsiliasi Bank (T1, belum diputuskan).

**Letaknya di kode** (`laravel_backend`, `404ca75`)

| Dokumen | Berkas | Fungsi `create` |
|---|---|---|
| Pembayaran Lainnya | `app/Modules/CashBank/Services/CashPaymentService.php` | baris 82, `'status' => 'draft'` lalu langsung selesai |
| Penerimaan Lainnya | `app/Modules/CashBank/Services/CashReceiptService.php` | baris 86, sama |
| Transfer Bank | `app/Modules/CashBank/Services/BankTransferService.php` | baris 78, sama |

Ketiganya tidak membaca pengaturan posting perusahaan di mana pun.

**Cara modul lain melakukannya**

- Penjualan: `SalesReceiptService::create` menyimpan draf, lalu di transaksi database yang sama memanggil `post()` bila
  `shouldAutoPostOnCreateAccountingWorkflow()` bernilai benar. Fungsi itu ada di
  `app/Modules/Sales/Services/Concerns/HandlesSalesDocuments.php`.
- Pembelian: pola yang sama di `VendorPaymentService::create` dan `HandlesPurchaseDocuments.php`.
- Syaratnya: `approval_enabled` mati, mode `simple_auto_post`, dan `auto_post_transactions` menyala.

**Yang ikut terkait**

- **Pencairan Workspace memakai fungsi yang sama.** `WorkspaceDisbursementService` memanggil `CashPaymentService::create` saat QC disetujui,
  dan QC hanya bisa dibuka lagi selama kas keluarnya masih draf atau sudah dibatalkan (`WORKSPACE_QC_CANNOT_REOPEN`). Keputusan di atas
  belum membahas pencairan ini. **Diputuskan pemilik, 2 Januari 2027:** ikut langsung terposting.
- **Peringatan anggaran** untuk Pembayaran Lainnya sekarang dikirim di jawaban endpoint posting (`CashPaymentController::post`), bukan di
  jawaban saat menyimpan.
- **Memanggil posting dua kali aman.** `post()` ketiganya mengembalikan dokumen apa adanya bila statusnya sudah `posted`, tanpa jurnal
  kedua.

**Cara memeriksa hasilnya**

1. Perusahaan `simple_auto_post`, persetujuan mati: simpan masing-masing dari ketiga dokumen. Statusnya langsung `posted`, `journal_entry_id`
   terisi, dan jurnalnya tepat satu serta seimbang.
2. `draft_then_post`, `draft_approve_post`, dan `simple_auto_post` dengan persetujuan menyala: ketiganya tetap `draft`, tanpa jurnal.
3. Panggil posting lagi pada dokumen yang sudah terposting: tidak ada jurnal kedua.
4. Tanggal di bulan yang sudah ditutup, di `simple_auto_post`: ditolak, dan tidak ada draf yang tertinggal.
5. Pembayaran Lainnya dengan PPh yang dipotong: catatan pemotongannya terbentuk satu kali.
6. Saldo kas dan bank di laporan berubah tanpa langkah posting tambahan.
7. Pencairan Workspace berjalan sesuai jawaban pemilik untuk pertanyaan di atas.

**Untuk skill:** selama belum berubah, agent memposting sesudah menyimpan. Agent membaca status di jawabannya dulu, dan hanya memposting
bila masih `draft`, jadi skill tetap benar sesudah Finlite berubah.

## T1. Rekonsiliasi Bank selalu berstatus draf

- **Yang terjadi sekarang:** rekonsiliasi dibuat dengan status `draft`, dan tidak ada endpoint yang mengubahnya ke status lain. Selisih
  antara saldo rekening koran dan catatan tidak dihitung. Daftarnya hanya berisi transaksi di rentang tanggalnya, jadi yang belum
  muncul di bank dari bulan lalu tidak ikut. Memuat ulang daftar membuat semua barisnya dari awal tanpa centang.
- **Dilihat di:** `BankReconciliationService` (`create`, `refreshLines`, `markLines`) dan rute `cash-bank/bank-reconciliations`.
- **Tanda disengaja:** tes yang ada hanya memeriksa pembuatannya, dengan status `draft`. Rencana tutup periode menaruh
  `bank_reconciliation_check` sebagai rutinitas yang akan datang (`docs/implementation_plans/period-end-processing-implementation-plan.md`).
  Kodenya sendiri sudah menyebut rekonsiliasi yang "sudah final" (`TransactionDependents`). Status yang selalu draf juga tercatat
  sebagai temuan 23 di [tracker simulasi](../simulasi-perusahaan/TRACKER.md).
- **Untuk skill:** selisih dihitung skrip, hasilnya ditulis di catatan rekonsiliasi, dan daftar tidak dimuat ulang setelah dicentang.
- **Pertanyaan:** apakah Rekonsiliasi Bank memang dimaksudkan sebagai alat centang saja, tanpa status selesai?

## T2. Penyusutan bulan yang sudah ditutup tidak diposting menyusul

- **Yang terjadi sekarang:** jadwal penyusutan dimulai sebulan setelah tanggal mulai pakai. Tutup bulan hanya memposting jadwal bulan
  itu. Bila kartu aset dibuat setelah bulan jadwal pertamanya ditutup, jadwal bulan itu tetap ada dengan status `scheduled` dan tidak
  diposting di bulan berikutnya. Hal yang sama terjadi bila ada bulan yang tidak pernah ditutup.
- **Dilihat di:** `FixedAssetService` (`generateSchedules`, `postDepreciationPeriod`) dan `PeriodEndService::run`.
- **Tanda disengaja:** mulai sebulan setelah tanggal pakai, dan satu kali posting per bulan, tertulis jelas di
  `docs/accounting-setup-and-fixed-assets-context.md` dan rencana tutup periode. Kartu aset yang terlambat dibuat tidak dibahas di sana,
  dan tidak ditemukan tesnya.
- **Untuk skill:** kartu aset dibuat sebelum bulan jadwal pertamanya ditutup, dan bulan ditutup berurutan. Yang telanjur diserahkan ke
  orang.
- **Pertanyaan:** untuk kartu aset yang terlambat dibuat, apakah memang dimaksudkan bulannya dibuka kembali dulu atau dicatat manual?

## T3. Dokumen yang sudah dicentang di Rekonsiliasi Bank bisa dibatalkan

- **Yang terjadi sekarang:** mengubah atau menghapus dokumen kas, penerimaan pelanggan, atau Jurnal Umum yang barisnya sudah dicentang
  ditolak (`TRANSACTION_HAS_DEPENDENCY`). Membatalkannya (void) tidak melewati pemeriksaan yang sama, jadi diterima.
- **Dilihat di:** `TransactionDependents::reconciledJournals`, serta fungsi `void` di `CashPaymentService` dan `JournalEntryService`.
- **Tanda disengaja:** tes `test_cash_receipt_edit_and_reconciled_journal_blocks_changes` berisi catatan "Rekonsiliasi bank yang sudah
  dicentang mengunci transaksinya" dan menguji penghapusan. Pembatalan tidak disebut di tes atau dokumen yang dibaca.
- **Untuk skill:** sebelum mengusulkan pembatalan, agent memeriksa apakah dokumennya sudah dicentang, lalu memberi tahu orang.
- **Pertanyaan:** apakah pembatalan memang sengaja dibiarkan terbuka sebagai jalan koreksi?

## T4. Dokumen kas menerima akun utang, piutang, persediaan, uang muka, dan PPN

- **Yang terjadi sekarang:** Pembayaran Lainnya dan Penerimaan Lainnya menerima akun-akun itu, sedangkan Jurnal Umum menolaknya (T10).
  Laporan rekonsiliasi utang dan piutang mencocokkan jurnal dari dokumen pembelian dan penjualan, jadi baris dari dokumen kas tidak
  tampil di sana.
- **Dilihat di:** `CashPaymentService`, `CashReceiptService`, dan `ReconciliationReportService` (`glApByVendor`, `glArByCustomer`).
- **Tanda disengaja:** dokumen konteks menulis baris dokumen kas "post directly to selected COA lines", dan menaruh beban di luar utang
  dan piutang di sana. Tidak ditemukan tulisan atau tes khusus tentang akun utang atau piutang di dokumen kas.
- **Untuk skill:** agent tidak memakai akun-akun itu di dokumen kas. Pembayaran utang dan piutang lewat dokumennya sendiri. Saat tutup
  bulan, saldonya dibandingkan juga dengan neraca saldo.
- **Kaitan:** pemasok atau pelanggan di baris dokumen kas sudah ada di perbaikan 8, atas permintaan pemilik.
- **Pertanyaan:** apakah dokumen kas memang sengaja lebih longgar daripada Jurnal Umum?

## T5. Tutup bulan hanya memeriksa pengaturan

- **Yang terjadi sekarang:** daftar periksanya melihat periode, tahun buku, kunci periode, penyiapan perusahaan, akun aset tetap, dan
  jadwal penyusutan. Draf yang tersisa, bank, stok, dan utang atau piutang tidak ikut diperiksa. Bulan boleh ditutup walau bulan
  sebelumnya masih terbuka atau bulannya belum selesai. Tutup tahun tidak meminta semua bulannya ditutup.
- **Dilihat di:** `PeriodEndService::buildChecklist` dan `FiscalYearClosingService`.
- **Tanda disengaja:** isi daftar periksanya sama dengan rencana tahap pertama di
  `docs/implementation_plans/period-end-processing-implementation-plan.md`. Pemeriksaan stok dan bank ditulis di sana sebagai rutinitas
  yang akan datang, dan [fase 4 rencana AI agent](../ai-agent/phase-4-pemeriksaan.md) juga merencanakan pemeriksaan sebelum tutup bulan.
  Tes `test_annual_closing_gate_does_not_require_closing_monthly` menunjukkan tutup buku tidak diwajibkan di tengah tahun. Urutan
  penutupan antarbulan tidak disebut; yang disebut hanya membuka kembali, yang ditolak bila bulan sesudahnya sudah ditutup.
- **Untuk skill:** kelengkapannya diperiksa skill tutup-bulan sebelum bulan ditutup.
- **Pertanyaan:** apakah melompati bulan dan menutup bulan yang belum selesai memang diperbolehkan?

## T6. Transaksi tahun baru ditolak sampai tahun lama ditutup

- **Yang terjadi sekarang:** dokumen bertanggal tahun baru ditolak saat diposting (`PREVIOUS_FISCAL_YEAR_NOT_CLOSED`). Bila tahun lama
  dibuka kembali untuk koreksi, transaksi tahun baru ditolak lagi sampai tahun lama ditutup.
- **Dilihat di:** `AnnualClosingGateService`, `FiscalYearService`, dan `TransactionDateGuardService`.
- **Tanda disengaja:** ya, untuk keduanya. Ada tes `test_next_fiscal_year_date_is_blocked_if_active_fiscal_year_not_closed`, dan
  `FiscalYearReopenTest` berisi catatan "tahun lama jadi aktif lagi dan harus ditutup sebelum tahun berikutnya dipakai".
  [Rencana simulasi](../simulasi-perusahaan/README.md) juga menulis transaksi 2027 ditolak sebelum 2026 ditutup, dan uji penolakannya
  sudah dijalankan.
- **Untuk skill:** transaksi Januari ditahan sebagai antrean sampai tahun lama ditutup, lalu dikirim berurutan.
- **Pertanyaan:** apakah aturan ini memang dimaksudkan berlaku juga untuk penjualan harian di awal Januari?

## T7. Template Perdagangan Umum berisi akun dasar saja

- **Yang terjadi sekarang:** templatenya belum memuat akun untuk beban dibayar di muka (selain pajak), beban yang masih harus dibayar,
  utang lain, pinjaman, prive, perlengkapan, listrik, iklan, bunga pinjaman, biaya marketplace, dan selisih kas. Ada `6100 Beban
  Operasional Umum` untuk beban umum. Pengguna bisa menambah akun sendiri.
- **Dilihat di:** `config/coa_templates.php`, template `trading`.
- **Tanda disengaja:** template lain yang berisi akun juga tidak memuat hampir semuanya, jadi polanya sama. Catatan di berkas itu
  menjelaskan akun inti dan akun aset tetap, tetapi tidak menjelaskan mengapa akun sehari-hari di atas tidak ada.
- **Untuk skill:** akun yang belum ada dibuat dulu oleh klien di Bagan Akun sebelum peta akunnya diisi.
- **Pertanyaan:** apakah template memang sengaja dibuat ringkas dan sisanya ditambah tiap perusahaan?

## T8. Mode `draft_approve_post` tidak menahan dokumen kas

- **Yang terjadi sekarang:** di mode ini Jurnal Umum harus disetujui sebelum diposting. Pembayaran Lainnya, Penerimaan Lainnya, dan
  Transfer Bank tidak punya langkah persetujuan dan bisa diposting dari draf. Yang membatasinya adalah izin pengguna: tombol postingnya
  memerlukan izin `approve` untuk dokumen itu.
- **Dilihat di:** `CashPaymentService::post`, `JournalEntryService` (`JOURNAL_REQUIRES_APPROVAL`), dan `app/Modules/CashBank/Routes/api.php`.
- **Tanda disengaja:** izin `approve` pada tombol posting bisa berarti persetujuannya memang lewat izin.
  `docs/backend-missing-modules-audit.md` mencatat baru beberapa dokumen yang punya langkah setuju dan belum ada aturan persetujuan per
  dokumen. [Rencana paket langganan](../subscription-tiers/phase-2-peta-tier-dan-peluncuran.md) menulis mode ini sebagai "Draft →
  disetujui → posting" tanpa menyebut pengecualian.
- **Untuk skill:** di mode ini agent berhenti di draf untuk semua dokumen, termasuk dokumen kas.
- **Pertanyaan:** apakah untuk dokumen kas, izin posting itu memang sudah dianggap sebagai persetujuannya?

## T9. Jadwal penyusutan tetap setelah sebagian aset dilepas

- **Yang terjadi sekarang:** saat sebagian aset dilepas, harga perolehan, akumulasi, dan dasar penyusutannya berkurang, tetapi jadwal
  bulan-bulan berikutnya tetap memakai nilai sebelum pelepasan. Jadwal hanya dihapus bila seluruh aset dilepas.
- **Dilihat di:** `FixedAssetService::dispose`.
- **Tanda disengaja:** dokumen rancangan menulis cara yang berbeda dari kode: "Future depreciation after partial disposal uses the
  remaining depreciable basis" (`docs/implementation_plans/fixed-assets-implementation-plan.md`, juga di dokumen konteksnya). Tes yang ada
  menguji pelepasan seluruh aset; untuk pelepasan sebagian tidak ditemukan.
- **Untuk skill:** pelepasan sebagian aset ditandai untuk ditanyakan dulu.
- **Pertanyaan:** apakah aturannya berubah setelah dokumen rancangan itu ditulis?

## T10. Jurnal Umum menolak akun utang, piutang, dan akun berbuku pembantu lain

- **Yang terjadi sekarang:** Jurnal Umum menolak akun yang dipetakan sebagai utang usaha, piutang usaha, persediaan, uang muka
  pelanggan, uang muka pemasok, penerimaan barang yang belum ditagih, PPN Keluaran, dan PPN Masukan.
- **Dilihat di:** `JournalValidationService::validateNoControlAccounts`, dipanggil dari `JournalEntryService`.
- **Tanda disengaja:** ya. Ada tes `test_manual_journal_to_control_account_is_rejected`, dan pesannya menyebut akunnya "protected control
  account". Penolakan PPN juga tercatat sebagai temuan 19 di [tracker simulasi](../simulasi-perusahaan/TRACKER.md).
- **Yang perlu diketahui saat membaca rencana perbaikan:** perbaikan 8 menulis tidak ada larangan memakai akun utang atau piutang di
  Jurnal Umum. Kode yang dibaca menunjukkan larangannya ada.
- **Untuk skill:** pembelian kredit di luar modul pembelian memakai akun utang lain, bukan utang usaha.
- **Pertanyaan:** nanti, saat baris jurnal bisa membawa pemasok atau pelanggan (perbaikan 8), apakah larangan ini tetap berlaku?

## T12. Jurnal Umum langsung terposting walau persetujuan diwajibkan di `simple_auto_post`

- **Yang terjadi sekarang:** sakelar persetujuan (`approval_enabled`) bisa menyala bersama mode `simple_auto_post`. Dalam keadaan itu
  dokumen penjualan, pembelian, dan Penyesuaian Stok tersimpan sebagai draf, sedangkan Jurnal Umum langsung terposting.
- **Dilihat di:** `JournalEntryService` (saat membuat jurnal, hanya mode dan `auto_post_transactions` yang dibaca), dibandingkan dengan
  `HandlesSalesDocuments`, `HandlesPurchaseDocuments`, dan `StockAdjustmentService`, yang juga membaca `approval_enabled`.
- **Tanda disengaja:** tes jurnal menguji persetujuan di mode `draft_approve_post`. Gabungan di atas tidak ditemukan di tes atau dokumen
  yang dibaca.
- **Untuk skill:** agent mengikuti Finlite, jadi jurnalnya dikirim dan langsung terposting.
- **Pertanyaan:** apakah persetujuan memang hanya dimaksudkan untuk Jurnal Umum di mode `draft_approve_post`?
