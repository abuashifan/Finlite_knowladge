# Fase 6: PPh 21 karyawan

**Bukan modul penggajian.** Pengguna memasukkan gaji tiap orang sebulan sekali (ketik, salin dari bulan lalu, atau
Excel), lalu Finlite menghitung PPh 21 dan membuat jurnalnya. Slip gaji, absensi, dan iuran BPJS tidak dihitung.

## Yang dibangun (2027-01-01)

Menu **Pajak > PPh 21 Karyawan**, dengan izin sendiri (`tax.payroll.view`, `.edit`, `.approve`). Orang yang boleh melihat
pajak lain tidak otomatis boleh melihat gaji. Kalender Pajak menyembunyikan PPh 21 dari yang tidak berhak dan mengatakannya.

| Bagian | Isi |
|---|---|
| Karyawan | Jenis, NIK, status PTKP per 1 Januari, mulai dan berhenti bekerja, pajak ditanggung siapa, gaji sebelum memakai Finlite, dan bukti potong dari tempat kerja lama |
| Gaji per Bulan | Gaji dan pajak 12 bulan, batas setor, status, dan Excel setahun (Per Bulan dan BPA1) |
| Satu bulan | Gaji per orang, rumus pajak tiap orang dengan dasar hukumnya, posting, batal posting, dan setoran |
| Kalender Pajak | Setor PPh 21 (tanggal 15) dan lapor SPT Masa PPh 21 (tanggal 20) |

### Cara menghitung

| Penerima | Januari-November | Desember atau bulan gaji terakhir |
|---|---|---|
| Pegawai tetap | Bruto x tarif efektif bulanan (A, B, C) | Pajak setahun Pasal 17, dikurangi yang sudah dipotong |
| Tidak tetap, dibayar bulanan | Bruto x tarif efektif bulanan | Sama seperti bulan biasa |
| Harian atau borongan | Rata-rata sehari: tarif efektif harian, di atas Rp2,5 juta memakai 50% x Pasal 17 | Sama |
| Bukan pegawai (pekerja lepas) | 50% x imbalan x Pasal 17, dihitung per bulan | Sama |

- **Pajak ditanggung perusahaan** dihitung sebagai tunjangan pajak (gross-up), jadi gaji bersih tidak berkurang dan
  tunjangannya boleh menjadi biaya.
- **Tanpa NIK atau NPWP** pajaknya 20% lebih tinggi. Layar mengingatkan, tidak mengunci.
- **Kelebihan potong di akhir tahun** ditambahkan ke gaji bersih karyawan dan mengurangi setoran bulan itu. Bila masih
  lebih, sisanya mengurangi bulan berikutnya.
- **Gaji setahun belum lengkap**: layar meminta data dilengkapi dulu, dan belum menyebut ada kelebihan potong.

### Jurnal

Saat posting, pengguna memilih satu dari tiga:

1. **Gaji dan PPh 21**: debit Beban Gaji; kredit Hutang PPh 21, Hutang Potongan Gaji, dan kas/bank atau Hutang Gaji.
2. **PPh 21 saja**: untuk yang sudah mencatat gaji bersihnya sendiri. Debit Beban Gaji, kredit Hutang PPh 21.
3. **Tanpa jurnal**: untuk yang sudah menjurnal semuanya.

Premi asuransi bagian perusahaan dan natura hanya menambah dasar pajak. Bebannya dicatat saat dibayar.

## Di luar cakupan

- Komisaris, peserta kegiatan, pensiunan, dan pesangon (tarifnya berbeda).
- PPh 26 (orang luar negeri) dan PPh 21 ditanggung pemerintah.
- Berkas XML untuk Coretax (BPMP, BP21, BPA1): menunggu template dari pemilik produk. Sementara ini memakai Excel.

## Untuk konsultan

- Apakah premi JKK, JKM, dan BPJS Kesehatan bagian perusahaan sebaiknya diminta di layar atau dihitung otomatis.
- Pekerja lepas yang dibayar beberapa kali sebulan: Finlite menjumlahkan pembayaran sebulan sebelum tarif berlapis.

Contoh hitungan resmi di Lampiran PMK 168/2023 menjadi tes otomatis di `PayrollTaxCalculatorTest` (backend).
