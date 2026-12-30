import re,json
def rsc(s): return ''.join(json.loads('"'+m+'"') for m in re.findall(r'self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)',s))
def record(s):
    c=rsc(s); d=json.JSONDecoder()
    i=c.find('"Relasi":[')
    if i<0: return None
    # mundur ke '{' pembuka objek yang memuat Relasi
    for m in reversed([m.start() for m in re.finditer(r'\{',c[:i])]):
        try: o,_=d.raw_decode(c[m:])
        except Exception: continue
        if isinstance(o,dict) and 'Relasi' in o: return o
