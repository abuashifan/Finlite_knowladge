# Arsitektur

## Alur satu pertanyaan

1. Pengguna mengetik di panel Asisten. Backend memeriksa izin, langganan, persetujuan, dan kuota.
2. Pekerjaan masuk antrean. Layar menampilkan tahapnya, misalnya "Membaca laporan piutang".
3. Backend mengirim pertanyaan dan daftar alat ke Claude. Claude meminta alat, backend menjalankannya sebagai pengguna itu,
   lalu mengirim hasilnya. Diulang paling banyak 8 putaran.
4. Jawaban disimpan bersama sumbernya: laporan apa, periode apa, dan tautan untuk membukanya.

Antrean dipilih daripada jawaban mengalir langsung, karena satu jawaban bisa puluhan detik dan akan menahan satu proses PHP
serta koneksi database selama itu. Jawaban juga tidak hilang saat tab ditutup.

## Pilihan teknis

| Topik | Pilihan | Alasan |
|---|---|---|
| Cara memanggil | Claude API (Messages) dengan SDK PHP resmi, putarannya ditulis sendiri | Perlu memeriksa izin, mencatat biaya, dan membatasi tiap putaran |
| Managed Agents | Tidak dipakai dulu | Masih beta, riwayat sesi disimpan di penyedia sampai dihapus, dan kita tidak butuh komputer sementara yang disediakannya |
| Model | Mulai dari Claude Opus 5.6, effort `medium`, lalu bandingkan dengan yang lebih murah memakai soal uji | Mutu dulu, biaya kemudian dengan angka. Nama model di konfigurasi |
| Bila penyedia gagal | Pesan jelas dan kuota tidak berkurang | Finlite tetap jalan penuh tanpa AI |

## Tempat kode

- Backend: modul baru `app/Modules/Ai` untuk percakapan, putaran, kuota, dan rutenya.
- **Alat dimiliki modul asalnya.** Kontrak `AiTool` di `app/Shared/Ai`; Reports, Sales, Inventory, dan Tax mendaftarkan
  alatnya sendiri. Modul Ai tidak mengimpor Service modul lain, sesuai tes batas modul.
- Setiap alat punya: nama, penjelasan, izin yang dibutuhkan, bentuk isian, dan hasil yang sudah disaring. Alat yang
  penggunanya tidak berizin tetap ada di daftar, tetapi menolak saat dipanggil. Daftar alat yang sama untuk semua orang
  membuat bagian awal permintaan bisa dipakai ulang dari cache.
- Perintah tetap dan daftar alat tidak memuat nama perusahaan atau tanggal. Keduanya dikirim bersama pertanyaan.
- Tabel tenant: percakapan, pesan, usulan. Tabel pusat: pemakaian dan biaya per perusahaan per bulan.
- Frontend: `src/modules/ai` dengan panel samping, data lewat TanStack Query.

## Kondisi sekarang (dicek 2027-01-02)

- Render: paket gratis, satu server. `Dockerfile` tidak menjalankan pekerja antrean.
- Antrean sudah dipakai impor Faktur Penjualan, Faktur Pembelian, dan Jurnal Umum (`ImportBatchJob`). Tanpa pekerja, impor itu
  akan berhenti di status "committing". Di perusahaan uji belum pernah ada yang mencobanya, dan antrean live kosong.
  **Periksa:** nilai `QUEUE_CONNECTION` di Render. Bila `sync`, impor jalan langsung tanpa pekerja.
- Gerbang add-on, izin per pengguna, catatan audit, dan kunci dokumen sudah ada dan dipakai lagi.
