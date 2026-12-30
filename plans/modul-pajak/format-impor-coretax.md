# Format impor Coretax: yang sudah diketahui

Faktur keluaran dikumpulkan 2026-12-30 dari halaman pihak ketiga, **bukan dari berkas DJP**. Bukti potong dari berkas DJP.
Keduanya belum pernah dicoba di Coretax.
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

## Bukti potong unifikasi (BPPU): dari berkas DJP

Pemilik produk memberikan `bppu.xml` dan "BPPU Excel to XML v.3" dari situs DJP (2026-12-30). Contoh XML-nya disimpan di
`laravel_backend/tests/Fixtures/coretax/bppu.xml` dan dipakai tes. `BpuBulk` berisi `TIN` (NPWP pemotong, harus sama dengan
yang login) dan `ListOfBpu` > `Bpu`, dengan urutan:

| Elemen | Isi |
|---|---|
| `TaxPeriodMonth`, `TaxPeriodYear` | Masa pajak, mis. `1` dan `2025` |
| `CounterpartTin` | NPWP/NIK penerima, 16 angka |
| `IDPlaceOfBusinessActivityOfIncomeRecipient` | ID TKU penerima, 22 angka |
| `TaxCertificate` | Fasilitas: `N/A`, `TaxExAr22`, `TaxExAr23`, `TaxExIntDep`, `TaxExIntPhtb`, `DTP`, `PP23` (surat keterangan UMKM), `ETC` |
| `TaxObjectCode` | Kode objek pajak, mis. `24-104-56` (jasa angkutan) |
| `TaxBase`, `Rate` | DPP dan tarif, desimal memakai titik. Tarif harus sama dengan kodenya kecuali memakai fasilitas |
| `Document`, `DocumentNumber`, `DocumentDate` | Dokumen dasar: `PaymentProof`, `CommercialInvoice`, `Contract`, `TaxInvoice`, dan lain-lain. `TaxInvoice` harus cocok dengan faktur pajak yang terdaftar |
| `IDPlaceOfBusinessActivity` | ID TKU pemotong, 22 angka |
| `GovTreasurerOpt`, `SP2DNumber` | Hanya instansi pemerintah: `N/A` dan `xsi:nil="true"` |
| `WithholdingDate` | Tanggal pemotongan, `YYYY-MM-DD`, tidak boleh sebelum masa pajaknya |
