# Modul Pajak (add-on): Index

> **Agent: baca file ini PERTAMA, lalu [TRACKER.md](TRACKER.md).** Status pekerjaan hanya dicatat di
> TRACKER, supaya tidak ada dua tempat yang bisa berbeda.

Dibuat 2026-12-29 atas permintaan pemilik produk.

## Konteks

PPN otomatis/manual, status PKP, dan daftar tarif bertanggal sudah dibangun di aplikasi inti
(backend PR 74, frontend PR 52). Pemilik produk lalu bertanya apakah pajak penghasilan sebaiknya
add-on atau termasuk paket, dan meminta rencana add-on ini. Di tengah penyusunan ditambahkan satu
kebutuhan: **PPN LPG 3 kg**, yang cara hitungnya berbeda dari barang 11%.

## Yang masuk paket dan yang jadi add-on

| Bagian | Tempat | Alasan |
|---|---|---|
| PPN barang biasa, laporan PPN, ekspor e-Faktur | Paket inti (sudah ada) | Bagian dari membuat faktur |
| **PPN LPG 3 kg** (Fase 1) | Paket inti | Tetap PPN. Tanpa ini faktur agen gas salah hitung, dan template akun "Agen Gas" sudah dijual di paket inti |
| PPh final UMKM (Fase 2) | **Add-on Pajak** | Hanya untuk sebagian klien, aturannya sering berubah |
| Pemotongan PPh 23 dan 4(2), bukti potong (Fase 3) | **Add-on Pajak** | sda. |
| Kalender, setoran, dan ekspor Coretax (Fase 4) | **Add-on Pajak** | sda. |
| PPh Badan dan angsuran PPh 25 (Fase 5) | **Add-on Pajak** | sda. |
| PPh 21 karyawan (Fase 6) | **Add-on Pajak** | Butuh data gaji |

## Fase

| Fase | Isi | Bergantung pada |
|---|---|---|
| [0](phase-0-fondasi-addon.md) | Fondasi add-on: langganan, gerbang, izin, katalog aturan pajak | - |
| [1](phase-1-ppn-lpg-3kg.md) | PPN LPG 3 kg (paket inti) | - (boleh dikerjakan sebelum Fase 0) |
| [2](phase-2-pph-final-umkm.md) | PPh final UMKM 0,5% dan pencatatan setoran | 0 |
| [3](phase-3-pemotongan-pph.md) | PPh 23 dan 4(2): dipotong oleh kita dan dipotong pelanggan | 0 |
| [4](phase-4-kalender-dan-coretax.md) | Kalender pajak dan ekspor XML Coretax | 2, 3 |
| [5](phase-5-pph-badan.md) | Koreksi fiskal, PPh Badan, PPh 25/29 | 2, 3 |
| [6](phase-6-pph-21.md) | PPh 21 karyawan (bukan modul penggajian) | 0 |

Aturan pajak yang dipakai, sumber, dan tingkat kepastiannya: [00-aturan-pajak.md](00-aturan-pajak.md).

## Keputusan

| Topik | Keputusan | Status |
|---|---|---|
| Bentuk | PPh sebagai add-on, PPN di paket inti | Usulan yang dipakai rencana ini, karena pemilik produk meminta rencana add-on |
| LPG 3 kg | Dihitung dengan skema sendiri | Diminta pemilik produk 2026-12-29 |
| LPG 3 kg di paket inti, bukan add-on | - | **Usulan, belum disetujui** |
| Tempat skema LPG | Melekat pada produk (fleksibel). Template Agen Gas hanya mengaktifkannya dari awal | **Usulan**, jawaban atas pertanyaan pemilik produk |
| Mesin langganan | Pakai tabel `plans` dan `subscriptions` yang sudah ada dengan `product = 'tax'` | Keputusan teknis |
| Cakupan add-on | Per client, berlaku di semua perusahaannya | **Usulan** (sama dengan add-on user) |
| Setelah add-on habis | Data tetap bisa dibaca dan diekspor, hanya tidak bisa menambah | Mengikuti aturan paket yang sudah ada ("hanya izin tulis") |

## Pertanyaan untuk pemilik produk

1. Harga add-on bulanan dan tahunan, dan apakah ada masa coba?
2. Apakah Basic boleh membeli, dan apakah Enterprise/Custom sudah termasuk? Usulan: semua tier boleh
   membeli; Custom termasuk.
3. Siapa konsultan pajak yang memeriksa hitungan sebelum dipakai klien? Usulan: wajib ada satu orang
   yang menyetujui setiap fase. Aplikasi menghitung, pengguna tetap bertanggung jawab atas pelaporannya.
4. LPG: klien Anda agen, pangkalan, atau keduanya? Apakah agen juga mencatat pendapatan ongkos angkut?
5. Tagihan jasa (belum dibayar) saat ini tidak bisa dicatat di Faktur Pembelian, hanya di Kas Keluar.
   Apakah perlu dibuka? Lihat Fase 3.

## Di luar cakupan

- Mengirim SPT langsung ke Coretax. Aplikasi hanya menyiapkan berkas untuk diunggah pengguna.
- Penggajian penuh (absensi, slip gaji, BPJS).
- PPh orang pribadi tarif progresif, PPnBM, pajak daerah, dan transaksi luar negeri (PPh 26).
- Konsultasi pajak.

## Aturan kerja

- Angka tarif **tidak boleh** ditulis di kode. Semuanya data dengan tanggal mulai berlaku.
- Dokumen menyimpan tarif dan dasar hitung yang dipakai. Perubahan aturan tidak mengubah dokumen lama.
- Semua jurnal lewat `SystemJournalBuilder`, mengikuti periode terkunci, bisa di-void, dan tidak pernah
  menulis ke tabel jurnal langsung.
- Modul backend baru `app/Modules/Tax`. Hubungan lintas modul mengikuti `ModuleBoundariesTest`.
- Setiap fase selesai bila: tes modul lulus, contoh hitungan di dokumen fase lulus sebagai tes, dicoba di
  browser, dan TRACKER diperbarui.
- Sebelum rilis ke klien sungguhan, daftar periksa cadangan Neon di
  `ekosistem-aplikasi-pendukung/08-finlite-pos-rencana-fase.md` tetap berlaku.
