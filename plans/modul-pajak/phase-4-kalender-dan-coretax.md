# Fase 4: Kalender pajak dan ekspor Coretax

1. **Kalender**: kewajiban per masa pajak dengan status belum dihitung, siap setor, sudah setor, sudah lapor,
   dan pengingat menjelang tenggat. Hari libur diambil dari data, bukan ditulis di kode.
2. **Setoran**: satu layar untuk semua jenis PPh, memakai pencatatan setoran dari Fase 2.
3. **Ekspor XML** bukti potong unifikasi (BPPU), lalu PPh 21 setelah Fase 6.
4. **Pemeriksaan sebelum ekspor**: NPWP/NIK kosong, alamat kosong, atau kode objek pajak belum dipilih
   ditampilkan per baris. Berkas tidak dibuat bila ada yang salah.
5. **Impor balik** nomor bukti potong dari Coretax bila formatnya tersedia.

## Yang harus dipastikan sebelum mulai

- Template XML terbaru diunduh manual dari situs DJP dan disimpan sebagai berkas uji.
- Hasil ekspor dicoba oleh pemilik akun Coretax sungguhan. **Tanpa itu fase ini tidak boleh dinyatakan
  selesai**, karena format hanya bisa dibuktikan oleh Coretax sendiri.
- Ekspor e-Faktur yang ada masih CSV. Periksa apakah masih diterima; bila tidak, perbaikannya masuk paket
  inti, bukan add-on.
