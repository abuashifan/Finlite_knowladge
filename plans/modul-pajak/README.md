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
| Tempat skema PPN (11%, 12%, LPG) | Melekat pada produk. Pengaturan hanya status PKP, dokumen hanya centang "Kena PPN" | **Diputuskan** pemilik produk 2026-12-29 |
| Mesin langganan | Pakai tabel `plans` dan `subscriptions` yang sudah ada dengan `product = 'tax'` | Keputusan teknis |
| Cakupan add-on | Per client, berlaku di semua perusahaannya | **Usulan** (sama dengan add-on user) |
| Siapa yang bisa membeli | Semua paket; tidak ada paket yang sudah termasuk | Keputusan pemilik produk 2026-12-29 |
| Masa coba | Ada, lamanya belum ditentukan | Keputusan pemilik produk 2026-12-29 |
| Setelah add-on habis | Data tetap bisa dibaca dan diekspor, hanya tidak bisa menambah | Mengikuti aturan paket yang sudah ada ("hanya izin tulis") |

## Prinsip: fleksibel, tetapi bisa menjelaskan

Permintaan pemilik produk 2026-12-29. Berlaku untuk semua fase; dipakai juga sebagai syarat selesai.

1. **Cari tahu dulu.** Sebelum satu fase dikerjakan, semua baris "Periksa" di
   [00-aturan-pajak.md](00-aturan-pajak.md) yang dipakai fase itu dicari jawabannya di naskah resmi. Yang
   tetap tidak pasti ditulis tidak pasti, tidak ditebak.
2. **Tetap fleksibel.** Pengguna boleh memilih dan mengubah. Pilihan yang tidak lazim diberi peringatan
   beserta akibatnya, bukan ditolak. Yang ditolak hanya data yang membuat hitungan salah, mis. HJE kosong.
3. **Setiap angka pajak bisa dijelaskan.** Di layarnya ada "Dari mana angka ini?": dasar hitung, tarif,
   rumus dengan angkanya, dasar hukum dan tanggal berlakunya, serta transaksi yang ikut dan yang tidak ikut
   beserta sebabnya.
4. **Tidak menyesatkan.** Hasil hitungan disebut perkiraan sampai aturannya diperiksa konsultan. Aplikasi
   tidak pernah menulis "aman" atau "pasti benar".
5. **Bahasa sederhana.** Istilah pajak (DPP, HJE, NITKU) diberi penjelasan singkat di tempatnya muncul.

## Jawaban pemilik produk (2026-12-29)

1. **Sasaran LPG**: agen, untuk klien ke depan (belum ada klien saat ini). Pangkalan boleh memakai, tetapi
   kemungkinannya kecil. Jadi alur agen didahulukan, dan rumus pangkalan tetap didukung.
2. **Harga** belum ditentukan. **Masa coba boleh ada**; lamanya belum ditentukan.
3. **Semua paket boleh membeli, dan tidak ada paket yang sudah termasuk add-on ini**, termasuk
   Enterprise dan Custom.
4. **Konsultan pajak** belum ditentukan. Kolom persetujuan di TRACKER tetap kosong sampai ada orangnya.
5. **Tagihan jasa yang belum dibayar**: ditunda, akan dibahas khusus oleh pemilik produk. Jangan
   dikerjakan sebelum pembahasan itu. Yang terpengaruh hanya Fase 3.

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
- Setiap fase selesai bila: memenuhi prinsip "fleksibel, tetapi bisa menjelaskan" di atas, tes modul lulus, contoh hitungan di dokumen fase lulus sebagai tes, dicoba di
  browser, dan TRACKER diperbarui.
- Sebelum rilis ke klien sungguhan, daftar periksa cadangan Neon di
  `ekosistem-aplikasi-pendukung/08-finlite-pos-rencana-fase.md` tetap berlaku.
