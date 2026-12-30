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
