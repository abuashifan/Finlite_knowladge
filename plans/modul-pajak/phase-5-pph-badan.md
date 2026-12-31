# Fase 5: PPh Badan, PPh 25, dan PPh 29

1. **Koreksi fiskal**: setiap akun laba rugi diberi perlakuan (diakui, tidak diakui, sebagian, atau sudah
   kena PPh final). Pengguna bisa menambah koreksi manual dengan alasan.
2. **Penyusutan fiskal**: masa manfaat fiskal per aset, selisihnya jadi koreksi.
3. **Kompensasi rugi** tahun sebelumnya.
4. **Hitung pajak** dengan tarif umum atau Pasal 31E, dikurangi PPh 23 yang dipotong pelanggan (Fase 3) dan
   PPh 25 yang sudah dibayar.
5. **PPh 25** tahun berikutnya: (pajak setahun − kredit pajak) / 12.
6. Kertas kerja bisa diekspor untuk konsultan pajak.

## Contoh hitungan (dijadikan tes)

Omzet Rp10 miliar, laba kena pajak Rp1 miliar:

- Bagian fasilitas: 4,8/10 × 1.000.000.000 = 480.000.000 × 11% = 52.800.000
- Sisanya: 520.000.000 × 22% = 114.400.000
- PPh Badan: **Rp167.200.000**

## Prasyarat

- ✅ Tutup buku tahunan memindahkan laba ke Laba Ditahan (dikerjakan 2026-12-30). Jurnal penutupnya bertanggal akhir
  tahun dan tidak ikut di laporan laba rugi, jadi hitungan PPh Badan tetap bisa membaca laba tahun yang sudah ditutup.
- ⬜ Daftar koreksi fiskal bawaan disetujui konsultan pajak. Dikerjakan lebih dulu atas permintaan pemilik produk; layar
  menyebut hasilnya perkiraan dan menandai koreksi yang masih tebakan.

## Yang dibangun (2026-12-31)

Menu **Pajak > PPh Badan**, untuk badan usaha dengan skema tarif umum. Empat bagian:

| Bagian | Isi |
|---|---|
| Hitungan Setahun | Hasil, hal yang perlu dicek, langkah hitungan dengan dasar hukum, koreksi, rugi tahun lalu, kredit pajak, posting, setoran PPh 29, Excel |
| Koreksi per Akun | Nilai tiap akun di pembukuan dan menurut pajak |
| Penyusutan Pajak | Kelompok dan metode tiap aset, selisihnya otomatis jadi koreksi |
| Angsuran PPh 25 | Angsuran 12 bulan, setoran, dan perkiraan angsuran tahun depan |

- **Posting** membuat jurnal 31 Desember: debit Beban PPh Badan; kredit PPh 23, PPh 22, dan PPh 25 dibayar di muka; sisanya
  Hutang PPh 29. Lebih bayar tetap di akun pajak dibayar di muka.
- **Urutan akhir tahun**: posting PPh Badan dulu, baru tutup buku. Bila tahunnya terlanjur ditutup, buka kembali, posting, lalu
  tutup lagi. Layar Tahun Buku memperingatkan bila PPh Badan belum diposting.
- **Transaksi berubah setelah posting**: layar menampilkan selisih dan tombol Hitung Ulang, tidak mengubah sendiri.
- **Di luar cakupan**: orang pribadi dengan tarif umum, bank, BUMN/BUMD, dan perusahaan terbuka, serta ekspor SPT Tahunan ke Coretax.
