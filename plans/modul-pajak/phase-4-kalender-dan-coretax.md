# Fase 4: Kalender pajak dan ekspor Coretax

**Status: butir 1, 2, dan 4 ✅ live 2026-12-30 (backend PR 83, frontend PR 60). Butir 3 untuk
bukti potong unifikasi live 2026-12-30 (backend PR 85, frontend PR 62), belum dicoba di Coretax sungguhan. Butir 5 belum.** Yang dibangun ada di bagian terakhir.

1. **Kalender**: kewajiban per masa pajak dengan status belum dihitung, siap setor, sudah setor, sudah lapor,
   dan pengingat menjelang tenggat. Hari libur diambil dari data, bukan ditulis di kode.
2. **Setoran**: satu layar untuk semua jenis PPh, memakai pencatatan setoran dari Fase 2.
3. **Ekspor XML** bukti potong unifikasi (BPPU), lalu PPh 21 setelah Fase 6.
4. **Pemeriksaan sebelum ekspor**: NPWP/NIK kosong, alamat kosong, atau kode objek pajak belum dipilih
   ditampilkan per baris. Bukti yang belum lengkap tidak ikut ke berkas dan jumlahnya disebutkan.
5. **Impor balik** nomor bukti potong dari Coretax bila formatnya tersedia.

## Yang harus dipastikan sebelum mulai

- Hasil pencarian format di internet: [format-impor-coretax.md](format-impor-coretax.md). Faktur keluaran sudah lengkap,
  bukti potong mengikuti berkas DJP.
- Template XML terbaru diunduh manual dari situs DJP dan disimpan sebagai berkas uji.
- Hasil ekspor dicoba oleh pemilik akun Coretax sungguhan, karena format hanya bisa dibuktikan oleh Coretax sendiri.
  Pemilik produk memutuskan (2026-12-31) fase ini selesai tanpa menunggu uji itu. Ujinya menyusul.
- Ekspor e-Faktur yang ada masih CSV. Periksa apakah masih diterima; bila tidak, perbaikannya masuk paket
  inti, bukan add-on.

## Yang sudah dibangun

- **Kalender Pajak** (`/tax/calendar`), diisi otomatis dari modul lain. Tidak ada hitungan pajak baru di sini.

  | Kewajiban | Tenggat | Muncul bila |
  |---|---|---|
  | Setor PPh final UMKM | Tanggal 15 bulan berikutnya | Skemanya final dan ada pajaknya. Setoran yang ber-NTPN dianggap sudah dilaporkan (Pasal 171 ayat 4) |
  | Setor PPh 23 dan 4(2) | Tanggal 15 bulan berikutnya | Ada bukti potong yang kita buat |
  | Lapor SPT Masa PPh Unifikasi | Tanggal 20 bulan berikutnya | Sama |
  | Setor dan lapor PPN | Akhir bulan berikutnya | Perusahaan PKP, juga pada bulan tanpa transaksi |
  | Lapor SPT Tahunan | 3 bulan (orang pribadi) atau 4 bulan (badan) setelah tahun pajak | Bentuk usaha sudah diisi |

- **Hari libur** ada di tabel pusat `national_holidays`, dari SKB 3 Menteri. Yang tercatat baru **2026 dan 2027**.
  Tahun 2028 perlu migrasi baru setelah SKB-nya terbit, biasanya bulan September. Tanggal Idulfitri dan
  Iduladha ditetapkan lagi dengan keputusan terpisah, jadi bisa berubah.
- **Sudah lapor** ditandai pengguna (tabel tenant `tax_filings`), karena Finlite tidak terhubung ke Coretax.
  Bila angkanya berubah setelah ditandai, selisihnya ditampilkan.
- **Pengingat** di Dashboard: tenggat yang sudah lewat atau tinggal 14 hari. Masa pajak yang lebih lama dari sebulan
  sebelum Profil Pajak dibuat tidak diingatkan, karena Finlite tidak tahu apakah sudah dilaporkan di tempat lain.
- **Setoran** semua jenis PPh bisa dicatat dari kalender, dan daftarnya ada di halaman yang sama.
- **Kelengkapan bukti potong** (PER-11/PJ/2025 Pasal 18 ayat 2): NPWP perusahaan, NITKU, penanda tangan, serta
  NPWP/NIK penerima. Berupa peringatan, tidak mengunci. Alamat hanya diminta untuk penerima luar negeri.

- **Berkas Coretax** di halaman Bukti Potong, per bulan. Isinya bukti yang kita buat dan belum bernomor, supaya
  bukti yang sama tidak dibuat dua kali di Coretax.
  - Berkas baru bisa diunduh bila NPWP (16 angka) dan NITKU (22 angka) perusahaan terisi.
  - Kode objek pajak diisi otomatis bila jenisnya hanya punya satu kode (sewa dan konstruksi). Untuk jasa dan
    penghasilan pasif dipilih pengguna, lalu diingat untuk penerima dan jenis yang sama. Hanya kode dengan tarif yang sama yang bisa dipilih.
  - Bukti yang dipotong dua kali lipat karena tanpa NPWP tidak ikut, karena Coretax mewajibkan nomor penerima dan
    tarif sesuai kodenya.
  - Dokumen referensi selalu Bukti Pembayaran (`PaymentProof`) dengan nomor Kas Keluar. Tempat kegiatan usaha
    penerima dianggap kantor pusat (NPWP ditambah enam nol).
  - Daftar kode ada di `laravel_backend/config/tax_objects.php`, disalin dari berkas DJP v.3. Perbarui bila DJP mengubahnya.

Batasannya: PPN di kalender adalah Keluaran dikurangi Masukan bulan itu, belum memasukkan kelebihan bulan
sebelumnya, dan setoran PPN masih dicatat di Pembayaran Lainnya. PPh 21, 22, 25, 26, dan PPh Badan belum dihitung.
