# Fase 1: PPN LPG 3 kg

Diminta pemilik produk 2026-12-29. Usulan: masuk **paket inti**, dan boleh dikerjakan sebelum Fase 0.
Aturan dan sumbernya: [00-aturan-pajak.md](00-aturan-pajak.md#ppn-lpg-3-kg).

## Bedanya dengan barang biasa

| | Barang biasa | LPG 3 kg (agen) |
|---|---|---|
| Dasar | Seluruh harga jual | Hanya **selisih** harga jual di atas HJE |
| Rumus | 11% × harga | 1,1/101,1 × (harga jual − HJE) |
| Posisi PPN | Ditambahkan di atas harga | **Sudah termasuk** di dalam harga |
| PPN pembelian | Bisa dikreditkan | **Tidak bisa**, jadi masuk harga pokok |

## Contoh hitungan (dijadikan tes)

Contoh resmi dari Lampiran PMK 62/2022: agen PKP menjual 5.000 tabung ke pangkalan. Harga jual agen
Rp14.000, HJE Rp12.750.

- Selisih: 5.000 × (14.000 − 12.750) = Rp6.250.000
- PPN: 6.250.000 × 1,1/101,1 = **Rp68.001,98**. Contoh resminya Rp68.001 karena dibulatkan ke bawah; sejak
  2026-12-30 Finlite membulatkan biasa ke dua angka di belakang koma.
- Pangkalan tetap membayar Rp70.000.000, tidak ditambah PPN.
- Pembanding: bila keliru memakai 11% dari harga, PPN-nya Rp7.700.000.

| Jurnal penjualan | Debit | Kredit |
|---|---:|---:|
| Piutang Usaha | 70.000.000 | |
| Pendapatan Penjualan Gas | | 69.931.998,02 |
| PPN Keluaran | | 68.001,98 |

### PPN Keluaran dan Masukan agen

- **PPN Keluaran**: polanya sama dengan barang biasa. Uang pangkalan yang dititipkan ke agen, dicatat sebagai
  utang pajak, bukan beban. Bedanya hanya dikeluarkan dari dalam harga, tidak ditambahkan di atasnya.
- **PPN Masukan**: polanya **berbeda**. PPN saat agen membeli LPG 3 kg tidak boleh dikreditkan (Pasal 9 ayat 2),
  jadi masuk harga pokok barang dan tidak mengurangi setoran.
- PPN Masukan LPG 12 kg dan barang lain yang PPN-nya biasa tetap bisa dikreditkan.

Contoh resmi kedua: pangkalan PKP menjual 1 tabung Rp15.500 dengan harga agen Rp14.000. PPN = **Rp16,32** (contoh resmi: Rp16).

Kasus lain yang harus dites: harga jual sama dengan HJE (PPN 0), harga jual di bawah HJE (PPN 0, bukan
minus), penjual bukan PKP (tidak ada PPN), dan satu faktur berisi LPG 3 kg dan LPG 12 kg.

## Melekat di template Agen Gas atau fleksibel?

Usulan: **fleksibel**. Skemanya melekat pada **produk**, bukan pada template perusahaan.

- Template di setup wizard hanya dipakai sekali saat perusahaan dibuat. Kalau skema ditanam di sana,
  perusahaan yang sudah jalan, toko kelontong yang juga pangkalan, atau agen yang memilih template lain
  tidak bisa memakainya.
- Agen gas juga menjual LPG 5,5 kg dan 12 kg dengan PPN biasa, jadi satu perusahaan butuh dua skema.
- **Diputuskan pemilik produk 2026-12-29:** jenis PPN (biasa 11%, barang mewah 12%, LPG 3 kg) dipilih di
  **produk**, bukan di Pengaturan atau dokumen. Ketiganya langsung tersedia untuk semua perusahaan; produk yang
  tidak diatur memakai PPN biasa. Tarif bertanggal juga diatur dari produk. Pengaturan hanya menyimpan status PKP,
  dan dokumen hanya punya centang "Kena PPN".

## Rancangan

1. **Skema pada pajak**: `taxes` ditambah kolom `method`: `percent` (sekarang) dan `margin_included` (LPG).
   Tarif skema LPG cukup disimpan sebagai 1,1 di riwayat tarif yang sama, karena 1,1/101,1 = tarif/(100+tarif).
2. **Pajak bawaan per produk**: produk mendapat `tax_id` opsional. Sekarang satu dokumen memakai satu
   pajak untuk semua baris; LPG 3 kg dan Bright Gas 12 kg dalam satu faktur butuh pajak berbeda per baris.
   Urutannya: pajak produk, lalu pajak yang dipilih di dokumen. Centang "Kena PPN" tetap menentukan
   apakah PPN dihitung.
3. **Harga acuan per produk bertanggal**: tabel `product_reference_prices` (produk, harga, mulai berlaku).
   Untuk agen isinya HJE, untuk pangkalan harga jual agen. HJE ditetapkan pemerintah dan bisa berbeda per
   daerah, jadi diisi pengguna.
4. **Harga acuan disimpan di baris dokumen** saat dibuat, supaya perubahan HJE tidak mengubah faktur lama.
   Bila belum ada harga acuan pada tanggal dokumen, simpan ditolak dengan pesan yang jelas.
5. **Baris harga termasuk pajak**: perhitungan dokumen, jurnal, retur, dan cetakan harus menerima baris
   yang PPN-nya di dalam harga. Penandanya `tax_reference_price` di baris; DPP-nya di `tax_base_amount`.
6. **PPN pembelian tidak dikreditkan**: PPN pada baris pembelian LPG masuk nilai persediaan. Mekanisme yang
   sama memperbaiki kekurangan lama: PPN pembelian perusahaan bukan PKP masih masuk PPN Masukan.
7. **Laporan PPN dan e-Faktur**: baris LPG tampil dengan dasar selisihnya. Kode transaksi disimpan per
   pajak; untuk skema LPG isinya 05.
8. **Finlite Kasir** punya pengaturan pajak sendiri. Catat apakah pangkalan memakai Kasir; bila ya, buat
   pekerjaan terpisah.

## Yang harus dipastikan sebelum mulai

- ~~Pembulatan yang dihasilkan Coretax~~: diputuskan dua angka di belakang koma, boleh direvisi nanti.
- Perlakuan pajak ongkos angkut agen.
