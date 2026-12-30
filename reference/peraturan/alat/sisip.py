"""Menyisipkan 'Pasal n' yang di PDF hanya berupa gambar: baca dengan OCR, letakkan sebelum baris yang sama di teks asli."""
import sys,re,json,subprocess,tempfile,glob,os,difflib
from concurrent.futures import ProcessPoolExecutor
os.environ['OMP_THREAD_LIMIT']='1'
nz=lambda l:re.sub(r'[^a-z0-9]','',l.lower())
def hal(a):
    f,i=a
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm','-r','150','-gray','-f',str(i),'-l',str(i),'-png',f,d+'/p'])
        g=glob.glob(d+'/*.png'); r=subprocess.run(['tesseract',g[0],'-','-l','ind','--psm','4'],capture_output=True).stdout.decode('utf8','ignore') if g else ''
    L=[x.strip() for x in r.split('\n') if x.strip()]; out=[]
    for k,l in enumerate(L):
        m=re.fullmatch(r'\W*Pasal ?([0-9IlO]{1,3}) ?([A-Z]?)\W*',l)
        if m and k+1<len(L): out.append((m[1].replace('l','1').replace('I','1').replace('O','0')+m[2],[nz(x) for x in L[k+1:k+3]]))
    return out
def olah(s,maks=170):
    T=json.load(open(f'teks/{s}.json')); d=max(T,key=lambda d:len(d['teks'])); 
    with ProcessPoolExecutor(3) as ex: P=[x for h in ex.map(hal,[(d['berkas'],i) for i in range(1,min(d['hal'],maks)+1)]) for x in h]
    L=d['teks'].split('\n'); N=[nz(l) for l in L]; pos=0; ok=0
    for n,(q) in P:
        for j in range(pos,len(N)):
            if len(q[0])>7 and N[j] and difflib.SequenceMatcher(None,N[j],q[0]).ratio()>.86:
                L.insert(j,f'Pasal {n}'); N.insert(j,'pasal'+n); pos=j+2; ok+=1; break
    d['teks']='\n'.join(L); d['sisip']=ok; json.dump(T,open(f'teks/{s}.json','w'),ensure_ascii=False); print(s,'terbaca',[p[0] for p in P],'tersisip',ok)
if __name__=='__main__':
    for s in sys.argv[1:]: olah(s)
