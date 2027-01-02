# Fase 0: Fondasi

Belum ada yang terlihat client selain layar menyalakan. Tujuannya: aman, terukur, dan bisa dimatikan.

## Isi

- Paket add-on `ai` di `plans`, gerbang `ai_assistant`, izin `ai.assistant.use` dan `ai.assistant.manage`.
- Layar persetujuan dan saklar per perusahaan.
- Kontrak `AiTool`, putaran percakapan, dan satu alat contoh (profil perusahaan dan periode yang terbuka).
- Kuota per perusahaan, catatan token dan biaya per permintaan, batas biaya bulanan seluruh Finlite, dan pemakaian di
  halaman admin.
- Server berbayar dengan pekerja antrean.
- **Soal uji**: sekitar 50 pertanyaan dengan jawaban pasti dari perusahaan contoh, termasuk pertanyaan yang datanya tidak ada,
  di luar izin, dan jebakan perintah di nama barang. Dipakai memilih model dan dijalankan lagi setiap perintah atau model
  diganti. Menjalankannya berbayar, jadi biayanya disetujui dulu.

## Tes wajib

- Tanpa add-on, tanpa izin, belum disetujui, atau kuota habis: ditolak dengan alasan yang benar, dan tidak ada data terkirim.
- Dua perusahaan tidak pernah tercampur, termasuk di antrean.
- Dua permintaan bersamaan di sisa kuota satu: hanya satu yang jalan.
- Penyedia gagal atau lambat: pesan jelas dan kuota kembali.
- Tes otomatis memakai penyedia tiruan, tidak memanggil API sungguhan.
