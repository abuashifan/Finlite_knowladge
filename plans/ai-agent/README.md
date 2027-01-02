# AI agent di Finlite: Index

> **Agent: baca file ini PERTAMA, lalu [TRACKER.md](TRACKER.md).** Status hanya dicatat di TRACKER.

Dibuat 2027-01-02 atas permintaan pemilik produk: "mulai buat plan integrasi AI agent ke sistem".
**Status: usulan. Belum ada kode dan belum ada yang disetujui.**

## Yang dimaksud di rencana ini

Asisten di dalam Finlite untuk client: menjawab pertanyaan dari data perusahaannya, membaca foto nota, dan menyiapkan
isian formulir. Bentuk kedua, yaitu client menyambungkan aplikasi AI miliknya sendiri ke Finlite, ada di Fase 5.

Konsultan pajak dengan AI **tidak termasuk**. Itu rencana tersendiri di [konsultan-pajak](../konsultan-pajak/README.md) dan
terhalang izin (PMK 55/2026).

## Tiga aturan utama

1. **AI tidak pernah menyimpan, memposting, atau menghapus.** AI hanya membaca data dan menyiapkan usulan. Usulan dibuka di
   formulir yang sudah ada, diperiksa orang, lalu orang itu yang menekan Simpan. Alasannya: di mode `simple_auto_post`
   menyimpan berarti langsung memposting, jadi "AI membuat draf" tidak aman di semua perusahaan.
2. **Angka berasal dari Finlite, bukan dari AI.** AI memanggil laporan yang sudah ada dan menyebut sumbernya. Jumlah, pajak,
   dan saldo dihitung kode Finlite. Kalau datanya tidak ada, jawabannya "tidak ada datanya".
3. **AI tidak bisa melihat lebih dari penggunanya.** Setiap alat memeriksa izin pengguna yang bertanya dan hanya membuka
   perusahaan yang sedang aktif.

Prinsip lama tetap berlaku: fleksibel, bisa menjelaskan, tidak menyesatkan, bahasa sederhana.

## Fase

| Fase | Isi | Manfaat untuk client | Bergantung pada |
|---|---|---|---|
| [0](phase-0-fondasi.md) | Fondasi: add-on, kuota, izin, persetujuan data, catatan pemakaian, server | - | Keputusan 1-5 di bawah |
| [1](phase-1-tanya-data.md) | Tanya data: laba, kas, piutang, utang, stok, dan cara memakai Finlite | Pemilik mendapat jawaban tanpa membuka banyak laporan | 0 |
| [2](phase-2-baca-nota.md) | Foto nota atau faktur pemasok menjadi isian formulir | Mengurangi mengetik | 0 |
| [3](phase-3-siapkan-transaksi.md) | Menyiapkan transaksi dari kalimat dan dari mutasi bank | Mengurangi mengetik | 1, 2 |
| [4](phase-4-pemeriksaan.md) | Pemeriksaan sebelum tutup bulan, dengan penjelasan | Kesalahan ketahuan lebih awal | 1 |
| [5](phase-5-akses-luar.md) | Client menyambungkan AI miliknya sendiri (MCP), baca saja | Bebas memakai alat sendiri | 1 |

Fase 1 dan 2 boleh ditukar. Setiap fase dicoba dulu di perusahaan uji sebelum dibuka.

## Dokumen pendukung

- [00-data-dan-keamanan.md](00-data-dan-keamanan.md): data apa yang keluar, aturan data pribadi, dan penyalahgunaan
- [01-arsitektur.md](01-arsitektur.md): cara kerjanya di Laravel dan React
- [02-biaya.md](02-biaya.md): perkiraan biaya dan kuota

## Keputusan yang ditunggu dari pemilik produk

| # | Pertanyaan | Saran |
|---|---|---|
| 1 | Mulai dari mana? | Fase 0 lalu Fase 1. Hanya membaca, jadi risikonya paling kecil dan alatnya dipakai lagi di fase lain |
| 2 | Dijual bagaimana? | Add-on tahunan terpisah dengan kuota per bulan. Biaya AI naik sesuai pemakaian, sedangkan harga langganan tetap |
| 3 | Server naik dari paket gratis Render? | Ya, sebelum dibuka ke client. Server gratis tidur saat sepi dan tidak punya pekerja latar belakang |
| 4 | Penyedia AI? | Claude API. Data API tidak dipakai melatih model secara bawaan, ada SDK PHP resmi, Indonesia didukung |
| 5 | Siapa yang memeriksa aturan data pribadi? | Ahli hukum, sebelum dibuka ke client sungguhan. Lihat dokumen 00 |
| 6 | Data gaji boleh dibaca AI? | Tidak, walau penggunanya punya izin gaji |
