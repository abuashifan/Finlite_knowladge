import glob,re,json
import pathlib
OUT=str(pathlib.Path(__file__).resolve().parent.parent)
beda=[];sedikit=[];ocr=[]
for f in sorted(glob.glob(OUT+'/naskah/*/*.md')):
    t=open(f).read(); nom=json.loads(re.search(r'^nomor: (.*)$',t,re.M)[1]); isi=t.split('## Naskah',1)[1]
    n=len(re.findall('^### Pasal',isi,re.M)); w=len(re.findall(r'[A-Za-z]{3,}',isi)); o=int(re.search(r'^halaman_ocr: (\d+)',t,re.M)[1])
    if o: ocr.append((f.split('/')[-1],o))
    if n<2 or w<250: sedikit.append((f,n,w))
    if 'sdsn' in f: continue
    a=re.sub(r'[^0-9]',' ',nom).split(); k=re.sub(r'[^A-Z0-9]','',isi[:4500].upper().replace('O','0')); 
    # nomor dan tahun harus muncul di awal naskah
    if a and not (re.search(rf'(?<!\d)0*{int(a[0])}(?!\d)',isi[:4500].replace('l','1').replace('I','1').replace('O','0')) and a[-1] in isi[:4500].replace(' ','')): beda.append((f,nom,re.sub(r'\s+',' ',isi[:260])))
print('nomor tidak cocok',len(beda)); [print('  ',*b) for b in beda]
print('pasal/kata sedikit',len(sedikit)); [print('  ',*b) for b in sedikit]
print('ocr',ocr)

# fakta yang sudah dicocokkan dengan mata ke naskahnya; harus tetap begitu setelah database diperbarui
import csv
ST={(r['peraturan'],r['pasal']):(r['status'],r['oleh']) for r in csv.DictReader(open(OUT+'/pasal.csv'))}
FAKTA=[('PMK 81 TAHUN 2024','217','dihapus','PMK 54 TAHUN 2025'),('PMK 81 TAHUN 2024','343','dihapus','PMK 53 TAHUN 2025'),('PMK 81 TAHUN 2024','392','diubah','PMK 1 TAHUN 2026'),
 ('PMK 81 TAHUN 2024','406A','disisipkan','PMK 1 TAHUN 2026'),('PMK 81 TAHUN 2024','286','berlaku',''),('PMK 81 TAHUN 2024','94','berlaku',''),('62/PMK.03/2022','5','diubah','PMK 11 TAHUN 2025'),
 ('PP 55 TAHUN 2022','59','dihapus','PP 20 TAHUN 2026'),('PP 55 TAHUN 2022','56','diubah','PP 20 TAHUN 2026'),('PP 55 TAHUN 2022','60','berlaku',''),('18/PMK.03/2021','105','dicabut','PMK 15 TAHUN 2025')]
salah=[(*f,ST.get(f[:2])) for f in FAKTA if ST.get(f[:2])!=f[2:]]
print('fakta tidak cocok',len(salah)); [print('  ',*b) for b in salah]
T=list(csv.DictReader(open(OUT+'/data/ter-pph21.csv')))
print('TER', {k:sum(r['kategori']==k for r in T) for k in 'ABC'}, 'bersambung', all(a['sampai_dengan']==b['di_atas'] for a,b in zip(T,T[1:]) if a['kategori']==b['kategori']))
