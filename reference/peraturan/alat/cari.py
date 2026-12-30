import re,html,subprocess,sys,json,urllib.parse as U,time
from concurrent.futures import ThreadPoolExecutor
def get(url):
    for i in range(4):
        r=subprocess.run(['curl','-sL','-m','40',url],capture_output=True,text=True)
        if 'dok/' in r.stdout and 'Ditemukan' in r.stdout: return r.stdout
        time.sleep(2*(i+1))
    return ''
def cards(s):
    from lib import rsc
    c=rsc(s); d=json.JSONDecoder(); out=[]
    for m in re.finditer(r'"data":(?=\{"produk_hukum_id")',c):
        out.append(d.raw_decode(c[m.end():])[0])
    return out
def total(s):
    m=re.search(r'Ditemukan\D{0,80}([\d.]+)',re.sub(r'<[^>]+>|<!-- -->','',s)); return int(m[1].replace('.','')) if m else 0
if __name__=='__main__':
    name,qs=sys.argv[1],sys.argv[2:]; res={}
    for q in qs:
        base='https://jdih.kemenkeu.go.id/search?'+q
        s=get(base); n=total(s); pages=min(-(-n//10),int(1e9))
        print(q,n,flush=True)
        def f(p):
            r=cards(get(base+f'&page={p}')); time.sleep(.3); return r
        with ThreadPoolExecutor(4) as ex:
            for r in ex.map(f,range(1,pages+1)):
                for x in r: res[x['slug']]=x
        json.dump(res,open(name+'.json','w'),ensure_ascii=False,indent=0)
        print(len(res),flush=True)
