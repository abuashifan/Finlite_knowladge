# Format impor Coretax: yang sudah diketahui

Dikumpulkan 2026-12-30 dari halaman pihak ketiga, **bukan dari berkas DJP**, dan belum pernah dicoba di Coretax.
Pakai sebagai bahan awal. Ekspor baru boleh disebut selesai setelah berkasnya diterima Coretax sungguhan.

## Faktur pajak keluaran: susunan lengkap sudah ditemukan

`TaxInvoiceBulk` berisi `TIN` (NPWP penjual, 16 angka) dan `ListOfTaxInvoice` > `TaxInvoice`. Urutan elemennya:

| Bagian | Elemen |
|---|---|
| Faktur | `TaxInvoiceDate`, `TaxInvoiceOpt` (selalu `Normal`), `TrxCode` (01-10), `AddInfo`, `CustomDoc`, `CustomDocMonthYear`, `RefDesc`, `FacilityStamp`, `SellerIDTKU` (22 angka) |
| Pembeli | `BuyerTin`, `BuyerDocument` (`TIN`, `National ID`, `Passport`, `Other ID`), `BuyerCountry` (`IDN`), `BuyerDocumentNumber` (`-` bila TIN), `BuyerName`, `BuyerAdress` (ejaannya memang begitu), `BuyerEmail`, `BuyerIDTKU` |
| Barang, di `ListOfGoodService` > `GoodService` | `Opt` (`A` barang, `B` jasa), `Code` (boleh `000000`), `Name`, `Unit` (kode `UM.0001`-`UM.0039`), `Price`, `Qty`, `TotalDiscount`, `TaxBase`, `OtherTaxBase`, `VATRate`, `VAT`, `STLGRate`, `STLG` |

- Pembeli tanpa NPWP: `BuyerTin` diisi 16 angka nol, dan `BuyerIDTKU` `000000`.
- `OtherTaxBase` sama dengan `TaxBase` bila tidak memakai DPP nilai lain. Untuk kode 04 isinya 11/12 dari `TaxBase`.
- `VAT` boleh berbeda dari tarif × DPP hanya untuk kode selain 01, 04, dan 09. Jadi kode 05 (LPG 3 kg) bisa diisi
  hasil hitungan sendiri.
- Angka paling banyak dua digit di belakang koma. Namun PER-11/PJ/2025 Pasal 129 ayat 2 meminta DPP dan PPN di
  faktur pajak dalam rupiah penuh, 0,50 ke atas naik. Contoh LPG 5.000 tabung: di pembukuan Rp68.001,98, di faktur Rp68.002.

Belum jelas: format tanggal (satu sumber `YYYY-MM-DD`, satu lagi `dd/MM/yyyy`), serta isi `Price`, `TaxBase`, dan
`VATRate` untuk LPG 3 kg.

Sumber: [Sipajak](https://www.sipajak.com/post/format-xml-faktur-pajak-coretax) (mengikuti contoh DJP v1.4),
[Indotaxnav](https://www.indotaxnav.id/artikel/cara-input-massal-faktur-keluaran-coretax) (template Excel v1.6.1),
[Ortax, PPN LPG](https://ortax.org/subjek-pilihan/1/bagaimana-perlakuan-ppn-atas-penyerahan-lpg).

## Bukti potong unifikasi (BPPU): susunannya belum ditemukan

Tidak ada halaman yang memuat nama elemennya. Yang diketahui baru datanya: NPWP pemotong dan penerima, NITKU, masa pajak,
fasilitas, kode objek pajak, DPP, tarif, dokumen referensi (jenis, nomor, tanggal), dan tanggal pemotongan.
Yang dibutuhkan adalah berkas DJP bernama **BPU Excel to XML.xlsx**. Kode objek pajaknya sudah ada di
naskah PER-11/PJ/2025.
