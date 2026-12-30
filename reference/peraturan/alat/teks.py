import sys,os,re,subprocess,json,html,tempfile,glob
from concurrent.futures import ProcessPoolExecutor
os.environ['OMP_THREAD_LIMIT']='1'
def bersih(t):
    t=t.replace('\r','').replace('\u00ad','').replace('\xa0',' ')
    L=[]
    for l in t.split('\n'):
        l=re.sub(r'\s+',' ',l).strip()
        if re.fullmatch(r'-?\s*\d{1,4}\s*-?|www\.jdih\.kemenkeu\.go\.id|jdih\.kemenkeu\.go\.id|SK No.{0,20}|PRES ?IDEN|REPUBLIK INDONESIA -?\d*-?',l): continue
        L.append(l)
    return re.sub(r'\n{3,}','\n\n','\n'.join(L)).strip()
def pdf(f):
    raw=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True).stdout.decode('utf8','ignore').split('\f')
    if raw and not raw[-1].strip(): raw=raw[:-1]
    out=[];ocr=0
    for i,h in enumerate(raw,1):
        if len(re.findall(r'[A-Za-z]{3,}',h))<12:
            with tempfile.TemporaryDirectory() as d:
                subprocess.run(['pdftoppm','-r','200','-gray','-f',str(i),'-l',str(i),'-png',f,d+'/p'],capture_output=True)
                g=glob.glob(d+'/*.png')
                if g:
                    r=subprocess.run(['tesseract',g[0],'-','-l','ind','--psm','4'],capture_output=True).stdout.decode('utf8','ignore')
                    if len(r.strip())>len(h.strip()): h=r;ocr+=1
        out.append(bersih(h))
    return '\n\n'.join(x for x in out if x),len(raw),ocr
def olah(slug):
    o=json.load(open(f'rec/{slug}.json')); hasil=[]
    for f in o['File']:
        m=f.get('MediaCatalog') or {}; e=(m.get('Ext') or '').lower(); d=f"file/{slug}__{m.get('Id','')[:8]}{e}"
        if not os.path.exists(d): continue
        try:
            if open(d,'rb').read(5)==b'%PDF-': t,h,oc=pdf(d)
            elif e in('.htm','.html'):
                b=open(d,'rb').read(); s=b.decode('utf8','ignore') if b'utf-8' in b[:2000].lower() else b.decode('cp1252','ignore')
                t=subprocess.run(['pandoc','-f','html','-t','plain','--wrap=none'],input=s.encode(),capture_output=True).stdout.decode(); t=bersih(t)
                u=bersih(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?i)<(br|/p|/tr|/div|/li|/h\d)[^>]*>','\n',re.sub(r'(?is)<(script|style).*?</\1>|<!--.*?-->|[\r\n]+',' ',s)))))
                t,h,oc=(u if len(u)>2*len(t) else t),0,0
            elif e=='.docx': t=subprocess.run(['pandoc',d,'-t','plain','--wrap=none'],capture_output=True).stdout.decode(); t,h,oc=bersih(t),0,0
            else: t,h,oc='',0,0
        except Exception as x: t,h,oc='',0,0
        hasil.append(dict(ket=f['Keterangan'],id=m['Id'],nama=m['FileName'],berkas=d,hal=h,ocr=oc,teks=t))
    json.dump(hasil,open(f'teks/{slug}.json','w'),ensure_ascii=False)
    return slug,[(x['ket'],x['hal'],x['ocr'],len(x['teks'])) for x in hasil]
if __name__=='__main__':
    L=[s for s in open(sys.argv[1]).read().split() if os.path.exists(f'rec/{s}.json') and not os.path.exists(f'teks/{s}.json')]
    with ProcessPoolExecutor(3) as ex:
        for s,r in ex.map(olah,L): print(s,r,flush=True)
