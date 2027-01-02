# Fase 3: Siapkan transaksi

- **Dari kalimat**: "Bayar listrik 850 ribu dari BCA kemarin" membuka Pembayaran Lainnya yang sudah terisi.
- **Dari mutasi bank**: berkas mutasi dicocokkan dulu oleh aturan biasa (jumlah, tanggal, nomor). AI hanya mengusulkan akun
  untuk sisanya, dengan alasan dan contoh transaksi serupa sebelumnya.
- Yang didukung di awal: Pembayaran Lainnya, Penerimaan Lainnya, Faktur Penjualan, dan Jurnal Umum.
- Semua berupa usulan di formulir. Daftar mutasi bisa disetujui sekaligus, tetapi tetap lewat satu layar yang menampilkan
  setiap barisnya.

Yang harus diperiksa sebelum mulai: perilaku tiap formulir di ketiga mode transaksi (`simple_auto_post`, `draft_then_post`,
`draft_approve_post`).
