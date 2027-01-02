# Data dan keamanan

## Data yang keluar dari Finlite

Setiap pertanyaan mengirim ke penyedia AI: teks pertanyaan, hasil laporan yang diminta, dan foto nota (Fase 2). Isinya bisa
memuat nama pelanggan, pemasok, dan angka keuangan.

| Data | Aturan |
|---|---|
| Ringkasan laporan, saldo, daftar piutang dan utang | Boleh, sebatas yang dibutuhkan pertanyaan |
| Nama kontak | Boleh bila pertanyaannya tentang kontak itu |
| NIK, NPWP, nomor rekening, telepon, email, alamat | Tidak dikirim. Dihapus di alat, bukan dititipkan lewat perintah ke AI |
| Gaji dan PPh 21 | Tidak ada alatnya |
| Kata sandi, token, data perusahaan lain | Tidak mungkin terjangkau: alat hanya membuka perusahaan aktif |

Foto nota tidak bisa disaring isinya. Layarnya mengatakan itu sebelum foto pertama dikirim.

## Penyedia (Claude API), dicek 2027-01-02

- Data API komersial [tidak dipakai melatih model](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training),
  kecuali kita memilih ikut atau mengirim umpan balik.
- Model terbaru seperti Claude Opus 5.6 mewajibkan isi percakapan
  [disimpan 30 hari](https://privacy.claude.com/en/articles/15425996-data-retention-practices-for-covered-models).
  Model lain punya aturan berbeda; cek
  [halaman retensi](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) saat memilih model.
- Indonesia termasuk [negara yang didukung](https://www.anthropic.com/supported-countries).

## Aturan data pribadi Indonesia

- **UU 27/2022 Pasal 56**: mengirim data pribadi ke luar Indonesia boleh bila negara tujuan setara perlindungannya, atau ada
  perlindungan memadai yang mengikat, atau ada persetujuan pemilik data.
- **PP 33/2026**, aturan pelaksananya, dilaporkan
  [berlaku 16 Januari 2027](https://www.pwc.com/id/en/pwc-publications/services-publications/digital-publications/government-regulation-33-2026-personal-data-protection.html),
  dengan bagian transfer ke luar negeri di Pasal 160-174. **Periksa:** naskah resminya belum dibaca dan belum ada di
  `reference/peraturan`.
- **Periksa:** siapa pengendali dan siapa prosesor antara client, Finlite, dan penyedia AI, serta isi perjanjiannya.
- Catatan di luar AI: server Finlite sekarang berada di Oregon, Amerika Serikat. Jadi pertanyaan transfer data sudah berlaku
  untuk seluruh Finlite, bukan hanya fitur ini. Sebaiknya diperiksa sekaligus.

## Persetujuan dan kendali

- Mati secara bawaan. Pemilik perusahaan menyalakannya setelah membaca data apa yang dikirim, ke mana, dan berapa lama.
  Siapa dan kapan menyalakannya dicatat.
- Bisa dimatikan kapan saja. Riwayat percakapan bisa dihapus dari Finlite, dengan keterangan bahwa salinan di penyedia
  terhapus menurut jadwal mereka.
- Percakapan disimpan di database perusahaan itu sendiri, hanya terlihat oleh penanyanya.

## Penyalahgunaan yang diantisipasi

| Ancaman | Pencegahan |
|---|---|
| Teks di nota, nama barang, atau catatan berisi perintah untuk AI | AI tidak punya alat menyimpan, mengirim, atau membuka internet. Yang terburuk hanya usulan salah, dan orang memeriksanya |
| Pengguna meminta data di luar izinnya | Izin diperiksa di alat, sama dengan izin laporannya |
| Angka karangan | Jawaban berangka wajib punya sumber dari alat. Diuji dengan kumpulan soal (Fase 0) |
| Pemakaian berlebihan | Kuota per perusahaan, batas per menit, batas putaran per pertanyaan, batas biaya bulanan seluruh Finlite |
| Nasihat pajak tanpa izin | AI hanya menampilkan angka dan status dari modul Pajak. Pertanyaan "sebaiknya bagaimana" diarahkan ke konsultan |
| Kunci API bocor | Hanya di environment server, tidak pernah di frontend |
