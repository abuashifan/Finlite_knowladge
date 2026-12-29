# Fase 6: PPh 21 karyawan

**Bukan modul penggajian.** Pengguna memasukkan penghasilan bruto per karyawan per bulan (ketik atau impor
Excel), sistem menghitung PPh 21 dan membuat jurnalnya.

1. Data karyawan memakai kontak `is_employee`, ditambah NIK, status PTKP, tanggal masuk dan keluar.
2. Januari-November memakai tabel TER; masa terakhir dihitung setahun dengan tarif Pasal 17.
3. Jurnal gaji: Beban Gaji (debit), Utang PPh 21 dan Kas/Utang Gaji (kredit).
4. Bukti potong bulanan dan tahunan, lalu ekspor lewat Fase 4.
5. Gaji adalah data sensitif: butuh izin sendiri (`tax.payroll.view`) dan tidak ikut `tax.view`.

## Yang harus dipastikan sebelum mulai

- Tabel TER lengkap dan PTKP yang berlaku, dimasukkan dari naskah resmi dan diperiksa dua orang.
- Contoh hitungan resmi DJP dijadikan tes. Belum ada contoh di sini karena tabelnya belum terverifikasi.
- Pegawai tidak tetap, bonus/THR, dan pajak ditanggung perusahaan (gross-up): masuk fase ini atau tidak?
