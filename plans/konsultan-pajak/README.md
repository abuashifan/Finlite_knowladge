# Sistem konsultan pajak, keuangan, dan akuntansi

Dibuat 2026-12-30 atas permintaan pemilik produk: Finlite selain aplikasi keuangan juga menjadi konsultan.
**Status: baru database peraturannya. Sistemnya belum dirancang dan belum disetujui.**

## Yang sudah ada

Database peraturan di [`reference/peraturan/`](../../reference/peraturan/README.md), termasuk status tiap pasal di `pasal.csv`.
Itu bahan untuk prinsip nomor 3 di bawah. Tanggal mulai berlaku per pasal (prinsip nomor 6) belum ada; yang ada baru
tanggal ditetapkan.

## Izin: harus beres sebelum jasa dijual

Dibaca dari naskah [PMK 55/2026](../../reference/peraturan/naskah/pmk/pmk-55-tahun-2026.md), berlaku sejak 24 Agustus 2026:

| Pasal | Isi |
|---|---|
| 3 | Setiap orang yang berprofesi sebagai Konsultan Pajak wajib memiliki Izin Konsultan Pajak |
| 4 | Izin A untuk orang pribadi, B untuk orang pribadi dan badan (kecuali PMA dan BUT), C untuk semua |
| 5 | Izin diberikan kepada orang: minimal S1, lulus uji kompetensi dan ujian profesi, punya pengalaman |
| 14 | Jasa konsultan pajak meliputi "pemberian opini atau konsultasi terkait perpajakan" dan perencanaan pajak |
| 15 | Kantor Konsultan Pajak wajib berizin Menteri |
| 16 | Bentuk PT: didirikan paling sedikit 1 konsultan berizin, dipimpin konsultan berizin, dan minimal 1 direktur serta 1 komisaris berizin (2/3 dari seluruh direksi dan komisaris bila lebih dari 2 orang) |

Jadi menjawab kasus pajak klien, dengan nama apa pun, berisiko dianggap jasa konsultan. Naskahnya tidak menyebut aplikasi
atau jawaban otomatis. Batas antara "menampilkan peraturan" dan "memberi konsultasi" **perlu ditanyakan ke ahli hukum
atau asosiasi konsultan** sebelum fitur tanya jawab dibuka untuk klien.

Mewakili klien di depan kantor pajak diatur terpisah di [PMK 44/2026](../../reference/peraturan/naskah/pmk/pmk-44-tahun-2026.md):
hanya konsultan berizin, "Pihak Lain" yang punya surat keterangan terdaftar, atau keluarga wajib pajak.
Jasa akuntan publik juga berizin tersendiri (UU 5/2011).

## Usulan prinsip

1. Jawaban selalu menyebut nomor peraturan, pasal, dan tautan sumbernya.
2. Tidak ada pasal yang cocok berarti "tidak tahu", bukan menebak.
3. Sebelum mengutip pasal, sistem memeriksa peraturan pengubahnya. Pasal yang sudah dihapus tidak boleh muncul sebagai jawaban.
4. Peraturan berstatus `periksa` atau `berlaku sebagian` tidak dipakai tanpa peringatan.
5. Pertanyaan yang berisiko (sengketa, pemeriksaan, perencanaan pajak) diteruskan ke konsultan manusia berizin.
6. Tanggal transaksi menentukan aturan yang dipakai, bukan tanggal pertanyaan.

## Keputusan yang ditunggu dari pemilik produk

- Siapa konsultan berizin yang bertanggung jawab: merekrut, bermitra, atau mengurus izin sendiri?
- Tahap pertama: hanya pencarian peraturan, asisten tanya jawab, atau langsung jasa konsultasi?
- Untuk semua klien atau add-on tersendiri?
