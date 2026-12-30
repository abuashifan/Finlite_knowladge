# Database peraturan pajak dan akuntansi

Bahan untuk [sistem konsultan](../../plans/konsultan-pajak/README.md) dan modul pajak. Diambil 2026-12-30 dari
[JDIH Kementerian Keuangan](https://jdih.kemenkeu.go.id), situs hukum resmi yang memuat UU, PP, Perpres, PMK, dan
peraturan Dirjen Pajak. **Bukan nasihat pajak.** Yang mengikat adalah naskah resminya, bukan salinan teks di sini.

## Isi

| Berkas | Isi |
|---|---|
| `katalog.csv` | 1.889 peraturan, termasuk yang sudah dicabut: nomor, judul, status, topik, tautan resmi |
| `hubungan.csv` | 1.743 hubungan antarperaturan: mencabut, mengubah, dicabut dengan, diubah dengan |
| `pasal.csv` | **Status tiap pasal**: berlaku, diubah, dihapus, disisipkan, atau dicabut, oleh peraturan apa, dan letak bunyi terbarunya |
| `perubahan.csv` | 569 perubahan per pasal, yang dibaca dari naskah peraturan pengubah dan pencabutnya |
| `koreksi_status.csv` | 35 peraturan yang di JDIH masih "berlaku" padahal sudah dicabut |
| `data/ter-pph21.csv` | Tabel tarif efektif bulanan PPh 21, siap dipakai aplikasi |
| `naskah/` | Naskah lengkap 330 peraturan yang relevan bagi usaha, dipecah per bab dan pasal |
| `alat/` | Skrip untuk mengambil ulang dan memperbarui |

**Mulai dari [`naskah/uu/sdsn-perpajakan-2023.md`](naskah/uu/sdsn-perpajakan-2023.md)**: UU KUP, PPh, PPN, PBB, Bea
Meterai, dan HPP yang sudah digabung dengan semua perubahannya sampai UU 6/2023, disusun DJP.

## Arti status

| Status | Arti |
|---|---|
| `berlaku` | JDIH menulis berlaku dan tidak ada catatan pencabutan |
| `berlaku sebagian` | Ada pasal yang sudah dicabut peraturan lain. Lihat Riwayat di naskahnya |
| `periksa` | JDIH menulis berlaku, tetapi riwayatnya mencatat pencabutan. Jangan dipakai sebelum dicek |
| `tidak berlaku` | Sudah dicabut, untuk transaksi lama. Umumnya hanya ada di katalog; 33 naskah yang statusnya dikoreksi tetap disimpan dengan peringatan |

## Sebelum mengutip pasal

Peraturan yang diubah **tidak digabung**: naskah PMK 81/2024 di sini adalah versi awal. Jadi:

1. Cari pasalnya di `pasal.csv`. Kolom `naskah` dan `baris` menunjuk bunyi yang terakhir.
2. Di naskah lama, pasal yang sudah berubah diberi catatan tepat di bawah judulnya, misalnya
   "Pasal ini dihapus oleh PMK 54 TAHUN 2025". Ringkasannya ada di awal naskah.
3. "Diubah" kadang hanya satu ayat, tetapi bunyi barunya selalu ditulis utuh satu pasal di peraturan pengubah.
4. Tanggal di daftar ini adalah tanggal **ditetapkan**. Tanggal mulai berlakunya bisa berbeda, lihat pasal penutupnya.

Daftar ini dibaca otomatis, jadi belum sempurna. Catatan "cek manual" di awal naskah berarti ada pengubah yang tidak
terbaca atau tidak ada di sini, umumnya peraturan lama. Nomor pasal di hasil pindai juga bisa salah baca. Tidak ditemukan
perubahan **bukan jaminan** pasalnya masih berlaku.

`koreksi_status.csv` dibuat karena JDIH tidak selalu mencatat pencabutan. Contoh: PP 74/2011 dicabut PP 50/2022, dan
PER-2/PJ/2024 (bukti potong PPh 21) dicabut PER-11/PJ/2025, tetapi keduanya masih tertulis berlaku di sana. Bila hanya
peraturan perubahannya yang tertinggal, ia dianggap gugur bersama peraturan yang diubahnya.

## Batasnya

- Status mengikuti JDIH, kecuali yang ada di `koreksi_status.csv`. Peraturan lama (sebelum 2010) sering masih tertulis "berlaku" walau isinya sudah tidak dipakai.
- **167 naskah adalah hasil pindai** (`hasil_pindai: ya`), kebanyakan UU, PP, dan PMK terbitan 2019-2023. Huruf dan
  angkanya bisa salah baca, misalnya "2021" menjadi "2O2I". **Cocokkan tarif dan jumlah ke berkas aslinya** lewat
  tautan `berkas`.
- Tabel di lampiran kehilangan bentuk kolomnya.
- Peraturan Dirjen Pajak hanya yang ada di JDIH. Belum ada, antara lain: PER-17/PJ/2015 (norma penghitungan). Situs
  pajak.go.id dan peraturan.bpk.go.id menolak akses otomatis.
- Yang naskahnya belum terbaca atau tidak tersedia di JDIH ada di daftar paling bawah.
- Surat edaran, putusan pengadilan, tarif bea masuk dan cukai, pajak daerah, serta perjanjian pajak dengan negara lain
  tidak diambil naskahnya.
- KEP-425/PJ/2019 hanya di katalog karena berisi daftar NPWP perusahaan. KEP-19/PJ/2026 juga, karena isinya 512 halaman
  tabel nilai objek PBB.
- UU Cipta Kerja hanya di katalog; bagian pajaknya sudah ada di naskah gabungan.
- **Standar akuntansi (SAK EP, SAK EMKM) tidak disimpan.** Itu terbitan Ikatan Akuntan Indonesia, bukan peraturan
  perundang-undangan, jadi izin pemakaiannya perlu ditanyakan ke [IAI](https://web.iaiglobal.or.id) dulu.

## Memperbarui

Jalankan dari folder kerja sementara, lalu periksa perubahannya sebelum commit:

```bash
mkdir -p rec file teks
python3 cari.py c_pajak 'q=pajak&order=desc'   # daftar; ulangi untuk pencarian lain
python3 ambil.py daftar.txt                    # riwayat dan berkas, satu slug per baris
python3 teks.py daftar.txt                     # ubah ke teks, OCR bila perlu
python3 pindai.py                              # tandai berkas hasil pindai
python3 bangun.py                              # tulis katalog, hubungan, dan naskah
python3 pasal.py                               # perubahan per pasal, koreksi status, catatan di naskah
python3 ter.py 2023pp058.pdf                   # tabel TER, hanya bila PP 58/2023 diganti
python3 periksa.py                             # nomor cocok, pasal terbaca, fakta yang sudah dicek
```

`putar.py` untuk PDF yang halamannya terputar, `sisip.py` untuk PDF yang nomor pasalnya berupa gambar. `pilih.py` berisi
aturan pemilihan topik. `bangun.py` **menghapus dan menulis ulang** folder `naskah/`, jadi `pasal.py` wajib dijalankan sesudahnya.
Sesudahnya, perbarui angka di panduan ini dengan tangan.

Pencarian JDIH melewatkan sebagian peraturan (PMK 72/2023, misalnya), jadi cocokkan juga dengan `sitemap.xml` di sana.
Butuh `pdftotext`, `pandoc`, dan `tesseract` bahasa Indonesia. Maksimal 3 unduhan bersamaan.

## Naskah yang belum ada

Masuk katalog dan masih dipakai, tetapi berkas di JDIH rusak, tidak terbaca, atau berisi peraturan lain:

- 191/PMK.010/2015: Penilaian Kembali Aktiva Tetap untuk Tujuan Perpajakan Bagi Permohonan yang Diajukan pada Tahun 2015 dan Tahun 2016
- PER-12/PJ/2026: Perubahan atas Peraturan Direktur Jenderal Pajak Nomor PER-11/PJ/2025 tentang Ketentuan Pelaporan Pajak Penghasilan, Pajak Pertambahan Nilai, Pajak Penjualan atas Barang Mewah, dan Bea Meterai dalam Rangka Pelaksanaan Sistem Inti Administrasi Perpajakan
- PER-23/PJ/2020: Bentuk dan Tata Cara Pembuatan Bukti Pemotongan/Pemungutan Unifikasi serta Bentuk, Isi, Tata Cara Pengisian dan Penyampaian Surat Pemberitahuan Masa Pajak Penghasilan Unifikasi
