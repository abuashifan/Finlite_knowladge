# Fase 2: Baca nota

Foto atau PDF nota menjadi isian **Faktur Pembelian** barang atau **Pembayaran Lainnya**.

## Alur

1. Unggah foto. AI membaca pemasok, nomor, tanggal, baris, jumlah, dan PPN.
2. Finlite mencocokkan pemasok dan barang dengan Data Utama. Yang tidak cocok dibiarkan kosong dan ditandai, tidak dibuatkan
   kontak atau barang baru diam-diam.
3. Finlite memeriksa: jumlah baris sama dengan total, tanggal di periode terbuka, dan nomor faktur pemasok belum pernah dipakai.
4. Formulir terbuka dengan isian itu, foto di sampingnya, dan bagian yang kurang yakin diberi tanda. Orang memeriksa lalu
   menyimpan.

## Batas

- **Tagihan jasa tidak termasuk.** Pemilik produk menunda pembahasannya, jadi jangan dikerjakan di sini.
- PPN mengikuti produk dan pilihan di dokumen. Hasil baca nota hanya dipakai membandingkan.
- Foto disimpan sebagai lampiran dan memakan kuota penyimpanan client. **Periksa:** tempat simpan berkas di server live belum
  permanen.

## Tes wajib

Minimal 30 nota asli dari beberapa jenis toko (izin pemiliknya, data disamarkan), termasuk foto miring, buram, dan tulisan
tangan. Yang diukur: berapa kolom benar, dan berapa kolom salah yang tidak ditandai. Angka kedua yang paling penting.
