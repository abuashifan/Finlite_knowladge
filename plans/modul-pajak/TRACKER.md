# Tracker Modul Pajak

Satu-satunya tempat status. Perbarui di commit yang sama dengan pekerjaannya.
Status: ⬜ belum · 🔄 dikerjakan · ⏸️ menunggu · ✅ selesai dan sudah di `main`

## Ringkasan

| Fase | Isi | Status | Backend | Frontend | Disetujui konsultan |
|---|---|---|---|---|---|
| - | PPN otomatis/manual, PKP, daftar tarif (paket inti) | ✅ live 2026-12-29 | [PR 74](https://github.com/abuashifan/laravel_backend/pull/74) | [PR 52](https://github.com/abuashifan/react_frontend/pull/52) | - |
| 0 | Fondasi add-on | ⬜ | - | - | tidak perlu |
| 1 | PPN LPG 3 kg | ⬜ | - | - | ⬜ |
| 2 | PPh final UMKM | ⬜ | - | - | ⬜ |
| 3 | Pemotongan PPh 23 dan 4(2) | ⬜ | - | - | ⬜ |
| 4 | Kalender dan ekspor Coretax | ⬜ | - | - | ⬜ |
| 5 | PPh Badan, 25, 29 | ⬜ | - | - | ⬜ |
| 6 | PPh 21 | ⬜ | - | - | ⬜ |

## Menunggu jawaban pemilik produk

- [ ] Harga dan masa coba add-on (Fase 0)
- [ ] Tier yang boleh membeli atau sudah termasuk (Fase 0)
- [ ] Konsultan pajak pemeriksa (Fase 1-6)
- [ ] LPG 3 kg masuk paket inti? Klien agen, pangkalan, atau keduanya? (Fase 1)
- [ ] Buka tagihan jasa di Faktur Pembelian? (Fase 3)

## Fase 0: Fondasi add-on

- [ ] Paket `tax` di `plans` dan produk `tax` di area admin (langganan, perpanjang, buka kunci, batal)
- [ ] `featuresFor()` menggabungkan fitur add-on
- [ ] Izin `tax.view`, `tax.manage`, `tax.settings`
- [ ] Katalog aturan pajak pusat bertanggal
- [ ] Profil pajak perusahaan dan identitas pajak kontak
- [ ] Pemetaan akun `tax.*` dan akun di template COA
- [ ] Menu Pajak, layar "Aktifkan add-on", bagian add-on di admin
- [ ] Tes wajib fase ini

## Fase 1: PPN LPG 3 kg

- [x] Kode faktur, pangkalan bukan PKP, dan PMK 53/2025 sudah dicek (2026-12-29)
- [ ] Pembulatan Coretax dan ongkos angkut dicek
- [ ] Skema `margin_included` pada pajak
- [ ] Pajak "PPN LPG 3 kg" di daftar tarif, aktif otomatis untuk template Agen Gas
- [ ] Pajak bawaan per produk dan pajak berbeda per baris
- [ ] Harga acuan (HJE) per produk bertanggal
- [ ] Penjualan: hitung, jurnal, retur, dan cetakan dengan PPN di dalam harga
- [ ] Pembelian: PPN yang tidak dikreditkan masuk persediaan (termasuk perusahaan bukan PKP)
- [ ] Laporan PPN dan e-Faktur
- [ ] Contoh hitungan lulus sebagai tes, dicoba di browser

## Fase 2: PPh final UMKM

- [ ] Kelayakan menurut PP 20/2026
- [ ] Omzet bulanan dari akun yang ditandai, ditambah omzet luar
- [ ] Hitung, posting, dan setor
- [ ] Contoh hitungan lulus sebagai tes, dicoba di browser

## Fase 3: Pemotongan PPh

- [ ] Kas Keluar: pilihan pemotongan dan jurnal
- [ ] Daftar bukti potong yang kita buat
- [ ] Penerimaan Penjualan: PPh dipotong pelanggan, terpisah dari diskon
- [ ] Kolom PPh di Rekap Faktur dan Pelunasan
- [ ] Contoh hitungan lulus sebagai tes, dicoba di browser

## Fase 4: Kalender dan Coretax

- [ ] Template XML terbaru tersimpan sebagai berkas uji
- [ ] Kalender dan pengingat
- [ ] Ekspor XML bukti potong unifikasi dengan pemeriksaan data
- [ ] Berkas diterima Coretax sungguhan

## Fase 5: PPh Badan

- [ ] Prasyarat: tutup buku memindahkan laba ke Laba Ditahan
- [ ] Koreksi fiskal per akun dan manual
- [ ] Penyusutan fiskal dan kompensasi rugi
- [ ] Hitung PPh Badan, kredit pajak, PPh 25, PPh 29
- [ ] Contoh hitungan lulus sebagai tes, dicoba di browser

## Fase 6: PPh 21

- [ ] Tabel TER dan PTKP terverifikasi
- [ ] Data karyawan dan impor penghasilan
- [ ] Hitung bulanan dan masa terakhir
- [ ] Jurnal, bukti potong, dan izin khusus data gaji
- [ ] Contoh resmi DJP lulus sebagai tes, dicoba di browser

## Catatan kemajuan

| Tanggal | Catatan |
|---|---|
| 2026-12-29 | Rencana dibuat. Belum ada kode untuk fase mana pun. Rumus PPN LPG dan contoh hitungan LPG diambil dari naskah resmi. |
