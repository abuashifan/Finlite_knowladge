"""OCR untuk PDF yang halamannya terputar 90 derajat: pilih arah dengan kata Indonesia terbanyak."""
import sys,glob,subprocess,tempfile,json,re,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
os.environ['OMP_THREAD_LIMIT']='1'
KATA=re.compile(r'\b(yang|dan|pajak|dengan|dalam|pasal|atau|untuk|nomor|tentang)\b',re.I)
def baca(p): return subprocess.run(['tesseract',p,'-','-l','ind','--psm','4'],capture_output=True,timeout=60).stdout.decode('utf8','ignore')
def hal(a):
    f,i=a
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm','-r','170','-gray','-f',str(i),'-l',str(i),'-png',f,d+'/p']); g=glob.glob(d+'/*.png')[0]; im=Image.open(g); best=''
        for r in (270,90,0):
            im.rotate(r,expand=True).save(d+'/r.png')
            try: t=baca(d+'/r.png')
            except subprocess.TimeoutExpired: continue
            if len(KATA.findall(t))>len(KATA.findall(best)): best=t
            if len(KATA.findall(best))>12: break
        return best
for s in sys.argv[1:]:
    T=json.load(open(f'teks/{s}.json'))
    for d in T:
        with ThreadPoolExecutor(3) as ex: P=list(ex.map(hal,[(d['berkas'],i) for i in range(1,d['hal']+1)]))
        d['teks']='\n\n'.join(P); d['ocr']=d['hal']; print(s,d['nama'],d['hal'],len(d['teks']),[len(KATA.findall(p)) for p in P])
    json.dump(T,open(f'teks/{s}.json','w'),ensure_ascii=False)
