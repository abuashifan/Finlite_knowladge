# Kunci jawaban

Dihitung dengan skrip di luar Finlite pada 2027-01-02, dari [01-skenario.md](01-skenario.md). Semua angka rupiah. Jurnal satu per
satu ada di [kunci-jurnal.csv](kunci-jurnal.csv).

Nilai negatif di akun aset berarti saldo kredit (misalnya akumulasi penyusutan). Utang dan modal ditulis positif.

# A. PT Simulasi Niaga

## Saldo di titik periksa

TP5 adalah saldo sebelum PPh Badan dan tutup buku.

| Akun | TP1 6 Jan 2026 | TP2 31 Mar 2026 | TP3 30 Jun 2026 | TP4 30 Sep 2026 | TP5 31 Des 2026 | TP7 30 Jun 2027 |
|---|---:|---:|---:|---:|---:|---:|
| 1100 Kas | 5.000.000 | 5.000.000 | 5.000.000 | 3.500.000 | 3.500.000 | 3.500.000 |
| 1110 Bank | 277.120.000 | 202.160.000 | 252.215.000 | 316.555.000 | 356.829.000 | 443.663.234 |
| 1120 Piutang Usaha | 0 | 108.225.000 | 111.000.000 | 111.000.000 | 111.000.000 | 128.094.000 |
| 1130 Persediaan | 0 | 16.500.000 | 29.400.000 | 27.440.000 | 36.760.000 | 28.940.000 |
| 1150 PPh 23 Dibayar di Muka | 0 | 0 | 0 | 200.000 | 200.000 | 0 |
| 1151 PPh 25 Dibayar di Muka | 0 | 0 | 0 | 0 | 0 | 2.565.966 |
| 1160 Sewa Dibayar di Muka | 24.000.000 | 18.000.000 | 12.000.000 | 6.000.000 | 0 | 2.000.000 |
| 1510 Kendaraan | 120.000.000 | 120.000.000 | 120.000.000 | 120.000.000 | 120.000.000 | 120.000.000 |
| 1511 Akumulasi Penyusutan Kendaraan | 0 | -4.000.000 | -10.000.000 | -16.000.000 | -22.000.000 | -34.000.000 |
| 1530 Peralatan | 48.000.000 | 48.000.000 | 48.000.000 | 48.000.000 | 48.000.000 | 48.000.000 |
| 1531 Akumulasi Penyusutan Peralatan | 0 | -2.000.000 | -5.000.000 | -8.000.000 | -11.000.000 | -17.000.000 |
| 2120 PPN Keluaran | 0 | 0 | 4.510.000 | 11.000.000 | 11.000.000 | 12.694.000 |
| 2140 PPN Masukan | 18.480.000 | 7.205.000 | 0 | 0 | 0 | 0 |
| 2171 Hutang PPh 21 | 0 | 2.640.000 | 405.000 | 405.000 | 609.000 | 405.000 |
| 2172 Hutang PPh 23 | 200.000 | 60.000 | 60.000 | 60.000 | 60.000 | 60.000 |
| 2173 Hutang PPh 4(2) | 2.400.000 | 0 | 0 | 0 | 0 | 0 |
| 2176 Hutang Potongan Gaji | 0 | 540.000 | 540.000 | 540.000 | 540.000 | 540.000 |
| 3100 Modal Pemilik | 500.000.000 | 500.000.000 | 500.000.000 | 500.000.000 | 500.000.000 | 500.000.000 |
| 3200 Laba Ditahan | 0 | 0 | 0 | 0 | 0 | 65.484.200 |
| Laba sejak awal tahun, belum ditutup | -10.000.000 | 15.850.000 | 57.100.000 | 96.690.000 | 131.080.000 | 146.580.000 |

## TP6: laporan tahun 2026

### Laba Rugi

Beban ditulis negatif.

| Akun | 2026 |
|---|---:|
| 4100 Pendapatan Penjualan | 1.210.000.000 |
| 4110 Retur Penjualan | -2.500.000 |
| 4120 Diskon Penjualan | -2.000.000 |
| 5100 Harga Pokok Penjualan | -730.020.000 |
| 5120 Selisih Persediaan | -600.000 |
| 6100 Beban Operasional Umum | -47.500.000 |
| 6110 Beban Sewa Gudang | -24.000.000 |
| 6130 Beban Gaji Karyawan | -234.000.000 |
| 6160 Biaya Admin Bank | -600.000 |
| 6170 Beban Penyusutan Kendaraan | -22.000.000 |
| 6172 Beban Penyusutan Peralatan | -11.000.000 |
| 6180 Beban Sumbangan | -5.000.000 |
| 6190 Denda Pajak | -100.000 |
| 7100 Pendapatan Bunga Bank | 500.000 |
| 8300 Beban PPh Final | -100.000 |
| **Laba sebelum PPh Badan** | **131.080.000** |
| 8310 Beban PPh Badan | -15.595.800 |
| **Laba bersih** | **115.484.200** |

### Neraca 31 Desember 2026, sesudah tutup buku

| Akun | Jumlah |
|---|---:|
| 1100 Kas | 3.500.000 |
| 1110 Bank | 356.829.000 |
| 1120 Piutang Usaha | 111.000.000 |
| 1130 Persediaan | 36.760.000 |
| 1510 Kendaraan | 120.000.000 |
| 1511 Akumulasi Penyusutan Kendaraan | -22.000.000 |
| 1530 Peralatan | 48.000.000 |
| 1531 Akumulasi Penyusutan Peralatan | -11.000.000 |
| 2120 PPN Keluaran | 11.000.000 |
| 2171 Hutang PPh 21 | 609.000 |
| 2172 Hutang PPh 23 | 60.000 |
| 2175 Hutang PPh 29 | 15.395.800 |
| 2176 Hutang Potongan Gaji | 540.000 |
| 3100 Modal Pemilik | 500.000.000 |
| 3200 Laba Ditahan | 115.484.200 |
| **Jumlah aset** | **643.089.000** |
| **Jumlah utang** | **27.604.800** |
| **Jumlah modal** | **615.484.200** |

### Arus kas langsung

Pengelompokan di Finlite boleh berbeda. Yang wajib sama adalah jumlah naik turunnya.

| Kelompok | 2026 | 2027 |
|---|---:|---:|
| Diterima dari pelanggan | 1.226.905.000 | 905.371.500 |
| Dibayar ke pemasok barang | -851.791.800 | -403.707.000 |
| Gaji, potongan gaji, dan pesangon | -226.161.000 | -179.191.000 |
| Sewa, jasa, dan biaya lain | -74.260.000 | -47.780.000 |
| Pajak dan denda, dikurangi pengembalian | -28.283.200 | -87.053.200 |
| Bunga bank bersih | 400.000 | 0 |
| Beli dan jual aset tetap, dengan PPN | -186.480.000 | 122.100.000 |
| Modal dan dividen | 500.000.000 | -670.069.300 |
| **Kas naik atau turun** | **360.329.000** | **-360.329.000** |
| Kas dan Bank akhir tahun | 360.329.000 | 0 |

### PPh Badan 2026

| Langkah | 2026 |
|---|---:|
| Laba sebelum PPh Badan | 131.080.000 |
| Koreksi: Sumbangan FPO-05 | 5.000.000 |
| Koreksi: Denda FPO-08 | 100.000 |
| Koreksi: PPh final FPO-06 | 100.000 |
| Koreksi: Bunga final FNE-01 | -500.000 |
| Koreksi: Penyusutan FPO-09 | 6.000.000 |
| Penghasilan kena pajak, dibulatkan ke ribuan | 141.780.000 |
| PPh Badan 11% (22% dengan potongan Pasal 31E) | 15.595.800 |
| Dipotong pelanggan, PPh 23 | -200.000 |
| Sudah dibayar, PPh 25 | 0 |
| **PPh 29 yang harus disetor** | **15.395.800** |

- Penyusutan: di pembukuan 33.000.000 (11 bulan, mulai bulan setelah dipakai), menurut pajak 27.000.000 (12 bulan, mulai bulan
  perolehan).
- Angsuran PPh 25 mulai masa April 2027: (15.595.800 - 200.000) / 12 = **1.282.983** per bulan. Sebelum itu nihil karena tahun pertama.

## PPN per bulan

| Masa | Keluaran | Masukan | Lebih bayar bulan lalu | Disetor | Lebih bayar dibawa | Tenggat |
|---|---:|---:|---:|---:|---:|---:|
| 2026-01 | 11.000.000 | 39.930.000 | 0 | 0 | 28.930.000 | - |
| 2026-02 | 11.000.000 | 0 | 28.930.000 | 0 | 17.930.000 | - |
| 2026-03 | 10.725.000 | 0 | 17.930.000 | 0 | 7.205.000 | - |
| 2026-04 | 11.000.000 | 21.450.000 | 7.205.000 | 0 | 17.655.000 | - |
| 2026-05 | 11.000.000 | -165.000 | 17.655.000 | 0 | 6.490.000 | - |
| 2026-06 | 11.000.000 | 0 | 6.490.000 | 4.510.000 | 0 | 2026-07-31 |
| 2026-07 | 11.000.000 | 20.218.000 | 0 | 0 | 9.218.000 | - |
| 2026-08 | 12.100.000 | 0 | 9.218.000 | 2.882.000 | 0 | 2026-09-30 |
| 2026-09 | 11.000.000 | 0 | 0 | 11.000.000 | 0 | 2026-11-02 |
| 2026-10 | 11.000.000 | 21.458.800 | 0 | 0 | 10.458.800 | - |
| 2026-11 | 10.780.000 | 0 | 10.458.800 | 321.200 | 0 | 2026-12-31 |
| 2026-12 | 11.000.000 | 0 | 0 | 11.000.000 | 0 | 2027-02-01 |
| 2027-01 | 12.694.000 | 22.154.000 | 0 | 0 | 9.460.000 | - |
| 2027-02 | 12.694.000 | 0 | 9.460.000 | 3.234.000 | 0 | 2027-03-31 |
| 2027-03 | 12.694.000 | 0 | 0 | 12.694.000 | 0 | 2027-04-30 |
| 2027-04 | 12.694.000 | 17.853.000 | 0 | 0 | 5.159.000 | - |
| 2027-05 | 12.694.000 | 0 | 5.159.000 | 7.535.000 | 0 | 2027-06-30 |
| 2027-06 | 12.694.000 | 0 | 0 | 12.694.000 | 0 | 2027-08-02 |
| 2027-07 | 2.557.500 | 0 | 0 | 2.557.500 | 0 | 2027-08-31 |
| 2027-08 | 12.100.000 | 0 | 0 | 12.100.000 | 0 | 2027-09-30 |

2026: dasar PPN keluaran 1.205.500.000, PPN keluaran 132.605.000, PPN masukan 102.891.800, disetor 29.713.200.

2027: dasar PPN keluaran 825.650.000, PPN keluaran 90.821.500, PPN masukan 40.007.000, disetor 50.814.500.

- Selisih PPN dan PPh 2026: pendapatan bersih di Laba Rugi 1.206.000.000, dasar PPN 1.205.500.000. Bedanya 500.000 bunga bank.
- Agustus 2027 seluruhnya dari penjualan aset. Bila laporan PPN Keluaran menampilkan nol, itu celah nomor 2, bukan salah isi.

## PPh 21

| Masa | K1 | K2 | Jumlah |
|---|---:|---:|---:|
| 2026: Januari, Februari, April-November | 360.000 | 45.000 | 405.000 |
| 2026: Maret, dengan THR | 2.160.000 | 480.000 | 2.640.000 |
| 2026: Desember, hitungan setahun | 642.000 | -33.000 | 609.000 |
| 2027: Januari, Februari, April-Juni | 360.000 | 45.000 | 405.000 |
| 2027: Maret, dengan THR | 2.160.000 | 480.000 | 2.640.000 |
| 2027: Juli, bulan terakhir | -2.611.000 | -705.000 | -3.316.000 |

### Hitungan bulan terakhir

|  | K1 2026 | K2 2026 | K1 2027 | K2 2027 |
|---|---:|---:|---:|---:|
| Gaji bruto | 156.000.000 | 78.000.000 | 96.000.000 | 48.000.000 |
| Biaya jabatan | 6.000.000 | 3.900.000 | 3.500.000 | 2.400.000 |
| Iuran pensiun | 4.320.000 | 2.160.000 | 2.520.000 | 1.260.000 |
| Penghasilan neto | 145.680.000 | 71.940.000 | 89.980.000 | 44.340.000 |
| Kena pajak setelah PTKP | 82.680.000 | 17.940.000 | 26.980.000 | 0 |
| Pajak setahun | 6.402.000 | 897.000 | 1.349.000 | 0 |
| Sudah dipotong | 5.760.000 | 930.000 | 3.960.000 | 705.000 |
| Kurang atau lebih potong | 642.000 | -33.000 | -2.611.000 | -705.000 |

## PPh 23 dan PPh 4(2)

| Masa | Jenis | Dipotong | Tenggat setor |
|---|---:|---:|---:|
| 2026-01 | PPh 23 | 200.000 | 2026-02-18 |
| 2026-01 | PPh 4(2) | 2.400.000 | 2026-02-18 |
| 2026-03 | PPh 23 | 60.000 | 2026-04-15 |
| 2026-06 | PPh 23 | 60.000 | 2026-07-15 |
| 2026-09 | PPh 23 | 60.000 | 2026-10-15 |
| 2026-12 | PPh 23 | 60.000 | 2027-01-15 |
| 2027-01 | PPh 4(2) | 1.400.000 | 2027-02-15 |
| 2027-03 | PPh 23 | 60.000 | 2027-04-15 |
| 2027-06 | PPh 23 | 60.000 | 2027-07-15 |
| 2027-09 | PPh 23 | 300.000 | 2027-10-15 |

## TP8: sebelum PPh Badan terakhir

Setelah Desember 2027 selesai, saldo yang boleh tersisa hanya:

| Akun | Saldo |
|---|---:|
| 1110 Bank | 622.225.251 |
| 1151 PPh 25 Dibayar di Muka | 3.848.949 |
| 3100 Modal Pemilik | 500.000.000 |
| 3200 Laba Ditahan | 65.484.200 |
| Laba 2027, belum ditutup | 60.590.000 |

## TP9: penutupan akhir

### Laba Rugi 2027

| Akun | 2027 |
|---|---:|
| 4100 Pendapatan Penjualan | 715.650.000 |
| 5100 Harga Pokok Penjualan | -400.460.000 |
| 6100 Beban Operasional Umum | -35.000.000 |
| 6110 Beban Sewa Gudang | -14.000.000 |
| 6130 Beban Gaji Karyawan | -144.000.000 |
| 6131 Beban Pesangon | -36.000.000 |
| 6160 Biaya Admin Bank | -600.000 |
| 6170 Beban Penyusutan Kendaraan | -14.000.000 |
| 6172 Beban Penyusutan Peralatan | -7.000.000 |
| 7200 Laba Pelepasan Aset Tetap | 6.000.000 |
| 8200 Rugi Pelepasan Aset Tetap | -10.000.000 |
| **Laba sebelum PPh Badan** | **60.590.000** |
| 8310 Beban PPh Badan | -6.004.900 |
| **Laba bersih** | **54.585.100** |

### PPh Badan 2027

| Langkah | 2027 |
|---|---:|
| Laba sebelum PPh Badan | 60.590.000 |
| Koreksi: Penyusutan FPO-09 | 21.000.000 |
| Koreksi: Pelepasan aset FNE-04 | -27.000.000 |
| Penghasilan kena pajak, dibulatkan ke ribuan | 54.590.000 |
| PPh Badan 11% (22% dengan potongan Pasal 31E) | 6.004.900 |
| Dipotong pelanggan, PPh 23 | 0 |
| Sudah dibayar, PPh 25 | -3.848.949 |
| **PPh 29 yang harus disetor** | **2.155.951** |

- Penyusutan di pembukuan 21.000.000. Menurut pajak nol, karena sisa nilai aset dibebankan di tahun pelepasan.
- Pelepasan aset di pembukuan rugi bersih 4.000.000 (pikap untung 6.000.000, peralatan rugi 10.000.000). Menurut pajak rugi
  31.000.000 (110.000.000 - 105.000.000 - 36.000.000). Bedanya 27.000.000.

### Pembagian sisa harta

| | Jumlah |
|---|---:|
| Saldo Bank setelah semua pajak | 620.069.300 |
| Pengembalian modal | 500.000.000 |
| Sisa laba untuk pemegang saham | 120.069.300 |

Cocokkan: laba bersih 2026 115.484.200 + laba bersih 2027 54.585.100 - dividen 50.000.000 = 120.069.300.

**Setelah tutup buku 2027, setiap akun bersaldo nol dan Neraca 31 Desember 2027 kosong.**

# B. Toko Simulasi (TP10)

| PPh final | Omzet bulan itu | Omzet sejak Januari | Kena pajak | PPh 0,5% |
|---|---:|---:|---:|---:|
| Januari-Agustus | 60.000.000 | 480.000.000 | 0 | 0 |
| September | 60.000.000 | 540.000.000 | 40.000.000 | 200.000 |
| Oktober | 60.000.000 | 600.000.000 | 60.000.000 | 300.000 |
| November | 60.000.000 | 660.000.000 | 60.000.000 | 300.000 |
| Desember | 60.000.000 | 720.000.000 | 60.000.000 | 300.000 |

| Laba Rugi 2026 | Jumlah |
|---|---:|
| Penjualan | 720.000.000 |
| Harga pokok | -432.000.000 |
| Biaya usaha | -60.000.000 |
| PPh final | -1.100.000 |
| **Laba bersih** | **226.900.000** |

Sebelum diambil pemilik: Kas dan Bank 346.900.000, persediaan dan utang nol, modal 120.000.000 ditambah laba 226.900.000.
Setelah diambil dan tutup buku, semua akun nol.
