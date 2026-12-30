import sys,json,os,subprocess,time,hashlib
from concurrent.futures import ThreadPoolExecutor
from lib import record
B='https://jdih.kemenkeu.go.id'
def curl(u,o,t=25): return subprocess.run(['curl','-sL','--connect-timeout','8','--speed-time','6','--speed-limit','100','-m',str(t),'-o',o,'-w','%{http_code} %{content_type}',u],capture_output=True,text=True).stdout
def satu(slug):
    try:
        r=f'rec/{slug}.json'
        if not os.path.exists(r):
            for i in range(7):
                h=f'rec/{slug}.html'; c=curl(f'{B}/dok/{slug}',h); o=None
                if c.startswith('200'): o=record(open(h,errors='ignore').read())
                os.path.exists(h) and os.remove(h)
                if o and o.get('Slug'): json.dump(o,open(r,'w'),ensure_ascii=False); break
                time.sleep(1+i*.5)
            else: return slug,'REC '+c
        o=json.load(open(r)); n=[];gagal=''
        for f in o['File']:
            m=f.get('MediaCatalog') or {}; e=(m.get('Ext') or '').lower()
            if e not in('.pdf','.htm','.html','.doc','.docx','.rtf'): continue
            d=f"file/{slug}__{m['Id'][:8]}{e}"; n.append(d)
            if os.path.exists(d) and os.path.getsize(d)>800: continue
            for i in range(7):
                c=curl((f"{B}/api/Medias/{m['Id']}" if i%2 else f"{B}/api/download/{m['Id']}/{__import__('urllib.parse').parse.quote(m['FileName'])}"),d,60)
                if c.startswith('200') and os.path.getsize(d)>800: break
                time.sleep(1+i*.5)
            else:
                if os.path.exists(d): os.remove(d)
                gagal=c
        time.sleep(.2); return slug,('ok %d'%len(n) if not gagal else 'SEBAGIAN '+gagal)
    except Exception as x: return slug,'ERR '+repr(x)[:120]
def urut(ex,L):
    from concurrent.futures import as_completed
    for f in as_completed([ex.submit(satu,s) for s in L]): yield f.result()
if __name__=='__main__':
    L=[l.strip() for l in open(sys.argv[1]) if l.strip()]
    with ThreadPoolExecutor(3) as ex:
        for i,(s,c) in enumerate(urut(ex,L)): print(i,s,c,flush=True)
