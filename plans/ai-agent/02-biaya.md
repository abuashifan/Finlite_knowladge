# Perkiraan biaya

Harga resmi [Claude API](https://platform.claude.com/docs/en/about-claude/pricing) per 1 juta token, dicek 2027-01-02.
Semua dibayar dalam dolar.

| Model | Masuk | Baca cache | Keluar |
|---|---|---|---|
| Claude Opus 5.6 | $4 | $0,20 | $20 |
| Claude Sonnet 5.6 | $2 | $0,10 | $10 |
| Claude Haiku 5.5 (sampai 100 ribu token) | $0,10 | $0,01 | $0,50 |

## Hitungan kasar per pekerjaan

**Ini perkiraan, belum diukur.** Anggapannya:

- Satu pertanyaan: 3 putaran, perintah dan alat 8.000 token per putaran dari cache, data baru 4.300 token, keluaran 3.000
  token termasuk proses berpikir.
- Satu nota: perintah 6.000 token dari cache, foto dan teks 5.000 token, keluaran 2.000 token.
- Kurs dianggap Rp16.500. Cek kurs sebenarnya saat menentukan harga.

| Model | Satu pertanyaan | Satu nota | 500 pertanyaan + 100 nota sebulan | Setahun |
|---|---|---|---|---|
| Claude Opus 5.6 | $0,087 (Rp1.430) | $0,061 (Rp1.010) | $50 | $594 (Rp9,8 juta) |
| Claude Sonnet 5.6 | $0,043 (Rp720) | $0,031 (Rp500) | $25 | $297 (Rp4,9 juta) |
| Claude Haiku 5.5 | $0,002 (Rp38) | $0,002 (Rp26) | $1,3 | $16 (Rp260 ribu) |

Bila cache kosong, pertanyaan pertama lebih mahal: Opus bertambah sekitar $0,04.

## Artinya

- Harga paket Pro di seeder Rp1.990.000 setahun (belum final). Satu client yang sering bertanya dengan model termahal bisa
  menghabiskan beberapa kali harga langganannya. Jadi **AI tidak bisa dimasukkan tanpa batas ke paket tahunan**.
- Selisih antarmodel sangat besar. Mutu tiap model diukur dengan soal uji di Fase 0, lalu dipilih yang termurah yang masih lulus.
- Kuota dihitung per perusahaan per bulan dalam "pertanyaan" dan "nota", bukan token, supaya client paham.

Contoh kuota untuk dibahas, biaya paling tinggi bila kuota habis tiap bulan:

| Kuota per bulan | Opus setahun | Sonnet setahun | Haiku setahun |
|---|---|---|---|
| 50 pertanyaan + 20 nota | $67 (Rp1,1 juta) | $33 (Rp550 ribu) | $2 (Rp29 ribu) |
| 200 pertanyaan + 50 nota | $245 (Rp4 juta) | $123 (Rp2 juta) | $7 (Rp107 ribu) |

Selain itu ada biaya server berbayar dan pekerja antrean di Render. **Periksa:** harganya belum dicek.
