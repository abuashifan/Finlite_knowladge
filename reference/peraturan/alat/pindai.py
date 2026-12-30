import glob,subprocess,json,re
from concurrent.futures import ThreadPoolExecutor
def f(d):
    if open(d,'rb').read(5)!=b'%PDF-': return d,None
    h=int((re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',d],capture_output=True,text=True,errors='ignore').stdout) or [0,0])[1]); n=min(h,12)
    o=subprocess.run(['pdfimages','-list','-l',str(n),d],capture_output=True,text=True,errors='ignore').stdout.split('\n')[2:]
    p={l.split()[0] for l in o if len(l.split())>5 and int(l.split()[3])>900 and int(l.split()[4])>1200}
    return d,(n>0 and len(p)>=.7*n)
r=dict(ThreadPoolExecutor(4).map(f,glob.glob('file/*'))); json.dump(r,open('pindai.json','w')); print(sum(bool(v) for v in r.values()),len(r))
