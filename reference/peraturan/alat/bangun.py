"""Menyusun katalog, hubungan, dan naskah ke Finlite_knowladge."""
import csv,json,os,re,shutil,glob
from pilih import p,sel,topik,lengkap,BENTUK,masuk,buang,T
import pathlib
OUT=str(pathlib.Path(__file__).resolve().parent.parent)
B='https://jdih.kemenkeu.go.id'
FOLDER={'Undang-Undang':'uu','Peraturan Pemerintah Pengganti Undang-Undang':'uu','Peraturan Pemerintah':'pp','Peraturan Presiden':'perpres','Peraturan Menteri':'pmk','Keputusan Menteri':'pmk','Peraturan Unit Eselon I':'djp','Keputusan Unit Eselon I':'djp'}
rapi=lambda s:re.sub(r'\s+',' ',s or '').strip().rstrip('.')
tgl=lambda s:(re.search(r'\d{4}-\d\d-\d\d',s or '') or [''])[0]
def rec(s):
    f=f'rec/{s}.json'; return json.load(open(f)) if os.path.exists(f) else None
def nomor(n): return re.sub(r'^PER ?DJP ','',re.sub(r'(\d)TAHUN(\d)',r'\1 TAHUN \2',rapi(n)))

RUSAK=set()
PINDAI=json.load(open('pindai.json'))
KATALOG_SAJA={'uu-6-tahun-2023','uu-11-tahun-2020','perpu-2-tahun-2022', # ribuan halaman; bagian pajaknya sudah di SDSN
 'kepdjp-kep-425-pj-2019', # daftar NPWP ratusan perusahaan, jangan disalin ke repo publik
 'kep-19pj2026'} # 512 halaman tabel nilai objek PBB
SDSN={'uu-6-tahun-1983':'KUP','uu-7-tahun-1983':'PPh','uu-8-tahun-1983':'PPN','uu-12-tahun-1985':'PBB'}
UU_UBAH={'uu-9-tahun-1994','uu-16-tahun-2000','uu-28-tahun-2007','uu-16-tahun-2009','perpu-5-tahun-2008','uu-7-tahun-1991','uu-10-tahun-1994','uu-17-tahun-2000','uu-36-tahun-2008','uu-11-tahun-1994','uu-18-tahun-2000','uu-42-tahun-2009','uu-12-tahun-1994'}
R={}
for f in glob.glob('rec/*.json'):
    o=json.load(open(f)); R[o['Slug']]=o
nama=lambda r:rapi(r['Nama']).lower()
dicabut_oleh={}; sebagian_oleh={}
for s,o in R.items():
    for r in o['Relasi']:
        n=nama(r)
        if n=='dicabut dengan': dicabut_oleh.setdefault(s,set()).add(nomor(r['Nomor']))
        if n=='mencabut': dicabut_oleh.setdefault(r['Slug'],set()).add(nomor(o['Nomor']))
        if n=='dicabut sebagian dengan': sebagian_oleh.setdefault(s,set()).add(nomor(r['Nomor']))
        if n=='mencabut sebagian': sebagian_oleh.setdefault(r['Slug'],set()).add(nomor(o['Nomor']))
def status(s):
    j=p[s]['status']
    if j=='Tidak Berlaku': return 'tidak berlaku'
    if s in dicabut_oleh: return 'periksa'
    if s in sebagian_oleh: return 'berlaku sebagian'
    return 'berlaku' if j=='Berlaku' else 'periksa'
def judul_baris(t):
    out=[]
    for l in t.split('\n'):
        l=l.strip()
        if re.fullmatch(r'[-+|=_:\s\u2500-\u257f\[\]]{3,}|\[\]',l): continue
        if l.startswith('|') and l.endswith('|') and len(l)>1: # tabel tata letak dari berkas HTML
            l=' '.join(c.strip() for c in l.split('|') if c.strip() and not re.fullmatch(r'[-\s]+',c.strip()))
            if not l: continue
        l=re.sub(r'-{6,}|\.{6,}|_{6,}','...',l)
        m=re.fullmatch(r'\W*(?:Pasal|PASAL|Pasa1|Pasai) ?([0-9IlO]{1,3}|[IVX]{1,5}) ?([A-Z]{0,2})\W*',l)
        if re.fullmatch(r'(BAB|Bab) [IVXLl1]+[A-Z]?\.?',l): l='## '+l
        elif m:
            n=m[1]
            if re.search(r'\d',n) or n in('l','I','ll'): n=n.replace('l','1').replace('I','1').replace('O','0')
            l=f'### Pasal {n}{m[2]}'
        elif re.fullmatch(r'(PENJELASAN|LAMPIRAN)( [IVXL]+)?( ATAS)?',l): l='## '+l
        out.append(l)
    return re.sub(r'\n{3,}','\n\n','\n'.join(out))
nomor_naskah=lambda t:(re.search(r"NOMOR\s*:?\s*([A-Z0-9][^\n]{0,40})",t[:2500]) or ["",""])[1]
def tulis(s,path):
    if s in RUSAK: return None
    x,o=p[s],R[s]; T_=[d for d in json.load(open(f'teks/{s}.json')) if d['nama']!='SDSN Pajak.pdf' and len(d['teks'])>=200]; isi=[];lamp=[];abst=[]
    inti=lambda d:re.sub(r'[^a-z]','',d['teks'].lower())
    def sama(d,L): # berkas yang sama dalam format lain, atau diunggah dua kali
        k=inti(d); return any(k[:600]==inti(e)[:600] or (len(k)>1500 and k[len(k)//2:len(k)//2+80] in inti(e)) for e in L)
    for d in sorted(T_,key=lambda d:-len(d['teks'])):
        k=(d['ket'] or '')+' '+d['nama']; aw=d['teks'].lstrip()[:600]
        if 'abstrak' in k.lower() or re.match(r'\W*ABSTRA[CK]',aw) or (len(d['teks'])<5500 and re.search(r'ABSTRAK',aw)): L=abst
        elif re.search(r'lamp',k,re.I) or aw.upper().startswith('LAMPIRAN'): L=lamp
        else: L=isi
        if not sama(d,L): L.append(d)
    if not isi and not lamp: return None
    m=re.search(r'NOMOR\s+PER ?- ?(\d+)/PJ/(\d{4})',(isi or lamp)[0]['teks'][:400])
    if m and x['bentuk']=='Peraturan Unit Eselon I' and x['no'] and (int(m[1]),int(m[2]))!=(x['no'],x['tahun']): return None # JDIH menempelkan berkas peraturan lain
    if len(re.findall(r'[A-Za-z]{4,}',(isi or lamp)[0]['teks']))<100: return None
    n=(isi or lamp)[0]; lain=(isi[1:]+lamp) if isi else lamp[1:]
    ps=bool(PINDAI.get(n['berkas']))
    P=o['PUU'] or {}; ocr=sum(d['ocr'] for d in [n]+lain); y=lambda v:json.dumps(v,ensure_ascii=False)
    h=['---',f'nomor: {y(nomor(o["Nomor"]))}',f'judul: {y(rapi(o["Judul"]))}',f'jenis: {y(x["bentuk"])}',f'topik: {topik(x)}',f'status: {status(s)}',
       f'ditetapkan: {tgl(P.get("TglPenetapan"))}',f'berlaku_sejak: {tgl(P.get("TglMulaiBerlaku"))}',f'sumber: {B}/dok/{s}',f'berkas: {B}/api/download/{n["id"]}/{n["nama"].replace(" ","%20")}',f'halaman_ocr: {ocr}',f'hasil_pindai: {"ya" if ps else "tidak"}','---','',f'# {nomor(o["Nomor"])}: {rapi(o["Judul"])}','']
    if status(s)=='periksa': h+=[f'> **Periksa keberlakuan.** JDIH menulis "{x["status"] or "-"}", tetapi riwayatnya mencatat pencabutan oleh {", ".join(sorted(dicabut_oleh.get(s,["-"])))}. Bisa jadi hanya sebagian.','']
    if ps or ocr: h+=['> **Hasil pindai.** Huruf dan angka di teks ini bisa salah baca. Cocokkan tarif, tanggal, dan jumlah dengan berkas aslinya.','']
    rel=[r for r in o['Relasi']]
    if rel: h+=['**Riwayat**','']+[f'- {rapi(r["Nama"])} {nomor(r["Nomor"])}: {rapi(r["Judul"])[:160]}' for r in rel]+['']
    if abst: h+=['## Abstrak resmi','',judul_baris(abst[0]['teks']),'']
    h+=['## Naskah','',judul_baris(n['teks'])]
    for d in lain: h+=['',f'## Berkas lain: {rapi(d["nama"])}','',judul_baris(d['teks'])]
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write('\n'.join(h).rstrip()+'\n'); return ocr
def sdsn():
    t=[d for d in json.load(open('teks/uu-7-tahun-1983.json')) if d['nama']=='SDSN Pajak.pdf'][0]
    h=['---','nomor: "SDSN 2023"','judul: "Susunan Dalam Satu Naskah Undang-Undang Perpajakan, edisi Mei 2023"','jenis: "Naskah gabungan (DJP)"','topik: kup','status: berlaku',f'sumber: {B}/dok/uu-7-tahun-1983',f'berkas: {B}/api/download/{t["id"]}/SDSN%20Pajak.pdf',f'halaman_ocr: {t["ocr"]}','---','','# Susunan Dalam Satu Naskah Undang-Undang Perpajakan (Mei 2023)','','> Gabungan UU KUP, PPh, PPN, PBB, Bea Meterai, dan HPP setelah semua perubahan sampai UU 6/2023. Disusun DJP untuk memudahkan membaca; yang mengikat tetap naskah undang-undang aslinya.','','## Naskah','',judul_baris(t['teks'])]
    os.makedirs(OUT+'/naskah/uu',exist_ok=True); open(OUT+'/naskah/uu/sdsn-perpajakan-2023.md','w').write('\n'.join(h)+'\n')
def main():
    shutil.rmtree(OUT+'/naskah',ignore_errors=True); os.makedirs(OUT,exist_ok=True); sdsn(); baris=[];gagal=[]
    pilihan={s for s in p if lengkap(p[s])}
    for s,x in p.items():
        t=T(x)
        if not(s in pilihan or (x['bentuk'] in BENTUK and masuk.search(t))): continue
        st=status(s); f=''
        if s in SDSN or s in UU_UBAH: f='naskah/uu/sdsn-perpajakan-2023.md'
        elif s in pilihan and s not in KATALOG_SAJA and st!='tidak berlaku' and s in R and os.path.exists(f'teks/{s}.json'):
            f=f'naskah/{FOLDER.get(x["bentuk"],"lain")}/{s}.md'
            if tulis(s,f'{OUT}/{f}') is None: gagal.append(s); f=''
        elif s in pilihan and s not in KATALOG_SAJA and st!='tidak berlaku': gagal.append(s)
        baris.append([nomor(x['nomor']),x['bentuk'],rapi(x['judul']),x['tahun'],tgl(x['tanggal_penetapan']),st,'; '.join(sorted(dicabut_oleh.get(s,[]))),topik(x),f,f'{B}/dok/{s}'])
    baris.sort(key=lambda b:(BENTUK.index(b[1]) if b[1] in BENTUK else 9,-(b[3] or 0),b[0]))
    with open(OUT+'/katalog.csv','w',newline='') as g:
        w=csv.writer(g); w.writerow(['nomor','jenis','judul','tahun','ditetapkan','status','dicabut_oleh','topik','naskah','sumber']); w.writerows(baris)
    H=set()
    for s,o in R.items():
        for r in o['Relasi']: H.add((nomor(o['Nomor']),rapi(r['Nama']).lower(),nomor(r['Nomor']),tgl(r['TglMulaiBerlaku'])))
    with open(OUT+'/hubungan.csv','w',newline='') as g:
        w=csv.writer(g); w.writerow(['peraturan','hubungan','peraturan_lain','sejak']); w.writerows(sorted(H))
    import collections as C
    print('katalog',len(baris),C.Counter(b[5] for b in baris)); print('naskah',len({b[8] for b in baris if b[8]}),C.Counter(b[8].split('/')[1] for b in baris if b[8])); print('hubungan',len(H)); print('tanpa naskah',len(gagal),gagal[:40])
    rd=OUT+'/README.md'; t=open(rd).read()
    N={b[0]:b[2] for b in baris}
    t=t.replace('@GAGAL@','\n'.join(f'- {nomor(p[s]["nomor"])}: {rapi(p[s]["judul"])}' for s in sorted(gagal)))
    t=t.replace('@PINDAI@',str(sum('hasil_pindai: ya' in open(f).read(900) for f in glob.glob(OUT+'/naskah/*/*.md'))))
    for a,b in (('@KATALOG@',len(baris)),('@HUBUNGAN@',len(H)),('@NASKAH@',len({b[8] for b in baris if b[8]}))): t=t.replace(a,f'{b:,}'.replace(',','.'))
    if '--final' in __import__('sys').argv: open(rd,'w').write(t)
if __name__=='__main__': main()
