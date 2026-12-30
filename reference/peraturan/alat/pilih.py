import json,re,glob,collections as C
p={}
for f in sorted(glob.glob('c_*.json')): p.update(json.load(open(f)))
BENTUK=('Undang-Undang','Peraturan Pemerintah Pengganti Undang-Undang','Peraturan Pemerintah','Peraturan Presiden','Peraturan Menteri','Peraturan Unit Eselon I','Keputusan Unit Eselon I','Keputusan Menteri')
T=lambda x:re.sub(r'\s+',' ',(x['judul']+' | '+' | '.join(((l or '').strip() for l in x['label'])))).lower()
TOPIK=[ # urutan = prioritas
 ('p3b',r'penghindaran pajak berganda|pertukaran informasi|persetujuan antara|persetujuan antar|konvensi multilateral|pajak minimum global|automatic exchange'),
 ('pbb-bphtb',r'bumi dan bangunan|\bpbb\b|perolehan hak atas tanah'),
 ('meterai',r'bea met?erai|bea materai|benda meterai'),
 ('umkm',r'peredaran bruto tertentu|usaha mikro|penyesuaian pengaturan di bidang pajak penghasilan'),
 ('pph-potong',r'pasal 21|pasal 22|pasal 23|pasal 26|pasal 4 ayat|pemotongan|konstruksi|persewaan|sewa tanah|pengalihan hak atas tanah|bunga deposito|bukti pot|dividen|unifikasi'),
 ('ppn',r'pertambahan nilai|\bppn\b|barang mewah|faktur|pengusaha kena pajak|dasar pengenaan pajak|lpg|liquefied'),
 ('pph',r'pajak penghasilan|\bpph\b|penyusutan|amortisasi|natura|tax holiday|harga transfer|hubungan istimewa|biaya|piutang yang nyata|zakat|pinjaman|utang dan modal'),
 ('akuntansi',r'akuntan|pembukuan|pelaporan keuangan|laporan keuangan|penilai publik|profesi keuangan'),
 ('konsultan',r'konsultan pajak|kuasa'),
 ('kup',r'pajak|perpajakan'),
]
masuk=re.compile(r'pajak|perpajakan|\bppn\b|\bpph\b|bea met?erai|bea materai|benda meterai|faktur|wajib pajak|penyusutan|cipta kerja|usaha mikro|akuntan|pembukuan|pelaporan keuangan|penilai publik|konsultan|hubungan keuangan antara pemerintah pusat')
buang=re.compile(r'bukan pajak|pnbp|kepabeanan|bea masuk|bea keluar|pajak ekspor|harga ekspor|cukai|tunjangan|kinerja pegawai|tata kerja|jabatan fungsional|pejabat fungsional|anggaran pendapatan|rincian .*dana|dana bagi hasil|alokasi|kawasan berikat|perwakilan negara asing|organisasi internasional|organisasi-organisasi|hulu minyak|hulu migas|panas bumi|minyak dan gas|pertambangan|pajak rokok|dana desa|pemerintah daerah|pajak daerah|pemungutan pajak daerah|insentif pemungutan|kode etik|pengadilan pajak|formasi|seragam|pendidikan (dan pelatihan|di luar)|barang milik negara|rekening kas|sistem akuntansi|akuntansi (piutang|pemerintah|instansi|bagian|badan layanan|utang|transfer|hibah)|laporan keuangan (pemerintah|kementerian|bagian)|surat berharga (negara|syariah)|obligasi|wilayah kerja|arsip|bank indonesia|kontraktor|karya pengusahaan|kontrak kerja sama|perbukuan|disiplin|situs web|naskah dinas|kompetensi pegawai|penghapusan piutang|juru ?sita|subsidi|angkutan udara|tiket|bekal khusus|jembatan|bertolak ke luar|vaksin|covid|corona|pusat pembinaan|pegawai di lingkungan|kantor pelayanan pajak|standar akuntansi pemerintah|akuntansi berbasis|tahun anggaran|perencanaan anggaran|loket|kas negara|hibah|kereta|tentara|pesawat|mata uang asing yang|perwakilan|bank tanah|telekomunikasi|kehutanan|energi dan sumber daya|pengadaan tanah|percepatan penyelenggaraan|instansi pemerintah|bendahara|likuidasi entitas|pengadaan (jasa|agen|barang)|tenaga pengkaji|lumpur|bencana|nanggroe|sensus pajak|pusat investasi|biaya operasional|investasi pemerintah')
def topik(x):
    t=T(x)
    for n,r in TOPIK:
        if re.search(r,t): return n
    return 'lain'
WAJIB='''uu-6-tahun-1983 uu-7-tahun-1983 uu-8-tahun-1983 uu-28-tahun-2007 uu-36-tahun-2008 uu-42-tahun-2009 uu-16-tahun-2009 uu-10-tahun-2020 uu-7-tahun-2021 uu-6-tahun-2023 uu-1-tahun-2022 uu-19-tahun-1997 uu-19-tahun-2000 uu-12-tahun-1985 uu-12-tahun-1994 uu-5-tahun-2011 uu-20-tahun-2008
pp-55-tahun-2022 pp-20-tahun-2026 pp-50-tahun-2022 pp-44-tahun-2022 pp-49-tahun-2022 pp-58-tahun-2023 pp-9-tahun-2022 pp-51-tahun-2008 pp-40-tahun-2009 pp-34-tahun-2017 pp-34-tahun-2016 pp-94-tahun-2010 pp-43-tahun-2025 pp-7-tahun-2021 pp-35-tahun-2023 pp-86-tahun-2021 pp-9-tahun-2021 pp-131-tahun-2000
pmk-81-tahun-2024 pmk-131-tahun-2024 pmk-11-tahun-2025 pmk-53-tahun-2025 pmk-54-tahun-2025 pmk-1-tahun-2026 pmk-168-tahun-2023 pmk-66-tahun-2023 pmk-72-tahun-2023 pmk-164-tahun-2023 62-pmk-03-2022 141-pmk-03-2015 51-pmk-010-2025 pmk-51-tahun-2025 pmk-37-tahun-2025 pmk-15-tahun-2025 pmk-28-tahun-2026 pmk-44-tahun-2026 pmk-118-tahun-2024 pmk-172-tahun-2023 54-pmk-03-2021 101-pmk-010-2016 197-pmk-03-2013 18-pmk-03-2021 68-pmk-03-2022 59-pmk-03-2022 58-pmk-03-2022 61-pmk-03-2022 64-pmk-03-2022 65-pmk-03-2022 71-pmk-03-2022 169-pmk-010-2015 pmk-78-tahun-2024 111-pmk-03-2014 175-pmk-01-2022
per-11pj2025 per-1pj2025 per-7pj2025 per-8pj2025 per-12pj2026 per-10pj2024 per-2pj2024 per-17pj2015 per-24pj2021'''.split()
def lengkap(x):
    b,t,y=x['bentuk'],T(x),x['tahun'] or 0
    if x['slug'] in WAJIB: return True
    if b not in BENTUK or x['status']!='Berlaku' or not masuk.search(t) or buang.search(t): return False
    if b in('Undang-Undang','Peraturan Pemerintah Pengganti Undang-Undang'): return True
    if topik(x)=='p3b': return False # hanya katalog
    if re.search(r'ditanggung pemerintah',t) and y<2026: return False
    if b=='Peraturan Pemerintah': return True
    if b=='Peraturan Presiden': return True
    if b=='Peraturan Menteri': return y>=2007
    if b=='Keputusan Menteri': return y>=2000 
    return y>=2018
sel={k:x for k,x in p.items() if lengkap(x)}
