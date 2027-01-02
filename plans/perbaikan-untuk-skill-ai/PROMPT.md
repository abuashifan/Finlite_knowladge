# Perintah untuk sesi coding Finlite

Salin teks di dalam kotak ke sesi coding yang membuka repo Finlite (`laravel_backend`, `react_frontend`, dan
`Finlite_knowladge`).

```text
Kamu akan mengerjakan rencana perbaikan Finlite untuk skill akuntansi AI.

Rencananya ada di repo Finlite_knowladge:
plans/perbaikan-untuk-skill-ai/README.md
Baca seluruhnya dulu, termasuk bagian "Rincian teknis". Baca juga CLAUDE.md dan AGENTS.md di laravel_backend dan
react_frontend, lalu ikuti aturannya (cara menjalankan tes, PR, dan larangan memakai `gh pr`).

Cara kerja:

1. Kerjakan satu perbaikan per giliran, dengan urutan di bagian "Urutan yang disarankan":
   paket kecil (4, 5, 6), lalu 8 (pemasok atau pelanggan di baris Jurnal Umum dan dokumen kas yang memakai akun
   utang/piutang), lalu 2 (agent menyimpan dan memposting), lalu 9, 10, 11 (nilai stok: retur saat stok habis, opname barang
   berstok nol, harga pokok setelah pembelian dibatalkan atau diubah), lalu 3 (tempat bukti), lalu 7 (pertanyaan agent),
   lalu 1 tahap A, dan terakhir 1 tahap B. Perbaikan 9, 10, 11 harus selesai sebelum perbaikan 1. Ongkir pembelian ditaruh paling akhir karena paling berisiko.
   Kalau aku minta urutan lain, ikuti permintaanku.

2. Sebelum menulis kode untuk satu perbaikan, bahas dulu denganku:
   - cek ulang kode sekarang, karena rencana ditulis 2 Januari 2027 dan bisa sudah berubah;
   - jelaskan dengan bahasa sederhana apa yang akan diubah dan apa akibatnya untuk pengguna;
   - ajukan pilihan yang berkaitan dari tabel "Pilihan yang perlu diputuskan", dengan saranmu;
   - tunggu jawabanku. Jangan mulai coding sebelum aku setuju.
   Aku bukan developer, jadi jelaskan tanpa istilah teknis yang tidak perlu.

3. Satu perbaikan satu branch, dimulai dari `main` terbaru, di tiap repo yang diubah. Buka PR saat siap ditinjau.
   Jangan merge sendiri; aku yang merge.

4. Jaga data dan jurnal yang sudah ada:
   - migrasi hanya menambah tabel atau kolom, dengan nilai bawaan untuk data lama;
   - jangan menghitung ulang, mengubah, atau memposting ulang dokumen dan jurnal yang sudah diposting;
   - nilai persediaan di kartu stok harus tetap sama dengan saldo akun persediaan di buku besar;
   - void dokumen baru harus membalik semua efeknya, termasuk stok dan jurnal;
   - jangan menjalankan `inventory:rebuild-stock-balances` untuk membetulkan saldo stok: perintah itu mengubah nilai barang
     keluar tanpa mengubah jurnal HPP-nya.

5. Tes sebelum merge:
   - jalankan tes lokal untuk modul yang diubah, dan tambahkan tes baru untuk perilaku baru;
   - untuk perbaikan 1, 2, 8, 9, 10, dan 11 (menyentuh stok, jurnal, izin, dan laporan utang/piutang), jalankan juga workflow
     tes penuh di branch lewat workflow_dispatch;
   - jangan bilang tes hijau sebelum run untuk commit terbaru selesai dan sukses.

6. Hal yang harus ditanyakan dulu kepadaku, walau rencananya sudah menyebutnya:
   - memilih atau membuat layanan berbayar, misalnya penyimpanan berkas untuk perbaikan 3;
   - mengubah pengaturan Render, Neon, atau production.

7. Setelah tiap perbaikan di-merge:
   - perbarui tabel "Status" di README rencana;
   - untuk perbaikan 2, ubah juga aturan 1 di plans/ai-agent/README.md sesuai keputusanku: agent boleh menyimpan
     dan memposting lewat API, mengikuti pengaturan posting perusahaan, tanpa batas nominal atau jenis dokumen khusus agent;
   - beri tahu aku apa yang berubah, supaya skill di repo Accounting_Skill (docs/finlite-peta-data.md) bisa disesuaikan.

Mulai dengan membaca rencana dan kodenya, lalu ajukan pembahasan untuk paket kecil (perbaikan 4, 5, 6).
```
