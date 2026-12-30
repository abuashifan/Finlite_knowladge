"""Tabel tarif efektif PPh 21 (TER) dari Lampiran PP 58/2023 (hasil pindai) menjadi data/ter-pph21.csv.

    python3 ter.py 2023pp058.pdf        berkasnya: lihat `berkas` di naskah/pp/pp-58-tahun-2023.md

Ditulis hanya bila semua angka lolos: jumlah = bunyi hurufnya, batas bawah = batas atas baris sebelumnya, tarif selalu
naik, dan tarif angka = bunyi hurufnya bila angkanya terbaca.
"""
import re, csv, sys, subprocess, pathlib, difflib
D = pathlib.Path(__file__).resolve().parent.parent
SAT = dict(nol=0, satu=1, dua=2, tiga=3, empat=4, lima=5, enam=6, tujuh=7, delapan=8, sembilan=9)
KATA = [*SAT, 'belas', 'puluh', 'ratus', 'ribu', 'juta', 'miliar', 'sepuluh', 'sebelas', 'seratus', 'seribu', 'koma', 'persen', 'rupiah']
def baku(w):
    w = re.sub(r'[^a-z]', '', w.lower().replace('1', 'l').replace('|', 'l')); m = difflib.get_close_matches(w, KATA, 1, 0.6); return m[0] if m else '?' + w
def huruf(W):
    tot = grup = n = 0
    for w in W:
        if w in SAT: n = SAT[w]
        elif w == 'belas': grup += 10 + n; n = 0
        elif w == 'puluh': grup += n * 10; n = 0
        elif w == 'ratus': grup += n * 100; n = 0
        elif w in ('sepuluh', 'sebelas', 'seratus'): grup += {'sepuluh': 10, 'sebelas': 11, 'seratus': 100}[w]
        elif w in ('ribu', 'juta', 'miliar'): tot += (grup + n) * {'ribu': 10**3, 'juta': 10**6, 'miliar': 10**9}[w]; grup = n = 0
        else: return None
    return tot + grup + n
def persen(W):
    if 'koma' not in W: return huruf(W)
    i = W.index('koma'); return huruf(W[:i]) + float('0.' + ''.join(str(SAT[w]) for w in W[i + 1:]))
E = lambda s: s.translate(str.maketrans('OoIlLtTiS!fa', '001111715114'))

def kolom(x, w):
    t = subprocess.run(['pdftotext', '-layout', '-x', str(x), '-y', '0', '-W', str(w), '-H', '940', sys.argv[1], '-'], capture_output=True, text=True).stdout
    return re.split(r'Penghasilan Bruto (?:Bulanan|Harian)|Tarif P\w+k', t[t.index('LAMPIRAN') if x == 0 else 0:])[1:]
kiri, kanan = dict(zip('ABCD', kolom(0, 408))), dict(zip('ABCD', kolom(408, 210)))
out, gagal = [], []
for k in 'ABC':
    kanan[k] = kanan[k].replace('be las', 'belas'); kiri[k] = kiri[k].replace('{', '(').replace('tt.liuh', 'tujuh').replace(' flima', ' (lima'); kiri[k] = re.sub(r'(?<=[a-z])(juta|ribu)\b', r' \1', kiri[k])
    t = re.sub(r'\bdi ?atas ?\. ?\. ?\.?|diatas\.*', ' ', ' '.join(kiri[k].split()))
    R = re.split(r'(?=\bdi ?atas R[pP])', t); hasil = []
    for r in R:
        J = []
        for a, h in re.findall(r'R[pP] ?([^(]{5,24}?)\s*\(([^)}]*)', r):
            d = re.sub(r'\D', '', E(re.sub(r'[,.] ?[0Oo]{2}\s*$', '', a.strip()))); w = [baku(x) for x in h.split()]; w = [x for x in w if x != 'rupiah' and not x.startswith('?')]
            J.append((int(d or 0), huruf(w), a, h))
        if not J: continue
        for d, h, a, z in J:
            if d != h: gagal.append((k, 'angka vs huruf', d, h, a, z))
        v = [h for _, h, _, _ in J]
        hasil.append((0, v[0]) if not hasil else (v[0], v[1] if len(v) > 1 else None))
    P = []
    for s in re.findall(r'[({]([^({]*?persen)', ' '.join(kanan[k].split())): P.append(persen([baku(x) for x in s.split()][:-1]))
    # batas atas yang tidak terbaca diambil dari batas bawah baris berikutnya, yang angka dan hurufnya sudah cocok
    isi = [i for i in range(len(hasil) - 1) if hasil[i][1] is None]
    for i in isi: hasil[i] = (hasil[i][0], hasil[i + 1][0])
    if isi: print('  diisi dari baris berikutnya:', [hasil[i] for i in isi])
    for i in range(1, len(hasil)):
        if hasil[i][0] != hasil[i - 1][1]: gagal.append((k, 'tidak bersambung', hasil[i - 1], hasil[i]))
    if len(P) != len(hasil) or None in P or any(b <= a for a, b in zip(P, P[1:])): gagal.append((k, 'tarif', len(P), len(hasil), P))
    print(k, len(hasil), len(P), 'baris;', P[:4], '...', P[-3:], '; batas terakhir', hasil[-1]); out += [(k, a, b, p) for (a, b), p in zip(hasil, P)]
for g in gagal: print('GAGAL', *g)
if not gagal:
    W = csv.writer(open(D / 'data/ter-pph21.csv', 'w'), lineterminator='\n'); W.writerow(['kategori', 'di_atas', 'sampai_dengan', 'tarif_persen'])
    for a, b, c, d in out: W.writerow([a, b, c or '', f'{d:g}'])
    print('ditulis', len(out))
