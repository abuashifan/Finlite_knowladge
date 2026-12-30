"""Mengurai peraturan pengubah menjadi daftar perubahan per pasal.

Hasil: perubahan.csv (pasal mana diubah, dihapus, disisipkan, atau dicabut, oleh apa, sejak kapan), pasal.csv (semua
pasal beserta status terakhirnya), dan catatan di bawah judul pasal yang terkena di naskah lamanya.
Yang tidak bisa diurai otomatis dicetak sebagai BELUM TERURAI, dan ditandai di naskahnya.
"""
import csv, re, sys, pathlib, collections
D = pathlib.Path(__file__).resolve().parent.parent
KAT = {r['nomor']: r for r in csv.DictReader(open(D / 'katalog.csv'))}
HUB = list(csv.DictReader(open(D / 'hubungan.csv')))
P = r'Pasal ?([\dlIOS]{1,3}(?: ?l?[A-F])?|\d{1,3} \d(?= dihapus| diubah))(?![\w/])'
TANDA = '> **Pasal ini '
RINGKAS = '> **Yang sudah berubah'
GUGUR = '> **Sudah tidak berlaku'
UU_SDSN = {f'UU {n}' for n in ('6 TAHUN 1983', '7 TAHUN 1983', '8 TAHUN 1983', '12 TAHUN 1985', '7 TAHUN 1991', '9 TAHUN 1994', '10 TAHUN 1994', '11 TAHUN 1994', '12 TAHUN 1994',
    '16 TAHUN 2000', '17 TAHUN 2000', '18 TAHUN 2000', '28 TAHUN 2007', '36 TAHUN 2008', '16 TAHUN 2009', '42 TAHUN 2009')}

ANGKA = str.maketrans('OolI', '0011')

def kunci(nomor):
    """'62/PMK.03/2022' dan 'PMK 81 TAHUN 2024' menjadi (jenis, nomor, tahun). Nomor PMK tidak berulang dalam setahun."""
    m = re.match(r'0*(\d+)/(PMK|KMK)\.[\d ]+/(\d{4})$', nomor) or re.match(r'(PMK|KMK|PP|UU|PERPU) (\d+) TAHUN (\d{4})$', nomor) or re.match(r'(PER|KEP)-0*(\d+)/PJ[./\d]*/(\d{4})$', nomor)
    if not m: return None
    return (m[2], int(m[1]), int(m[3])) if m[1].isdigit() else (m[1], int(m[2]), int(m[3]))

JENIS = {'Menteri Keuangan': 'PMK', 'Menteri': 'PMK', 'Pemerintah': 'PP', 'Direktur Jenderal Pajak': 'PER', 'Undang-Undang': 'UU', 'Keputusan Menteri Keuangan': 'KMK', 'Pemerintah Pengganti Undang-Undang': 'PERPU'}
KUTIP = re.compile(r'(?:Peraturan (Menteri Keuangan|Menteri|Pemerintah Pengganti Undang-Undang|Pem[a-z]+h|Direktur Jenderal Pajak)|(Undang-Undang|Keputusan Menteri Keuangan))(?: Republik Indonesia)? (?:N[oa]m[oe]r|No\.?) ?(?:PER ?- ?)?([\dOolI][\dOolI ]{0,4}?) ?(?:(?:/|,|\.|I) ?(?:PMK|KMK|PJ)[. ,]*[\dOolI ]{0,5}(?:/|\.|I) ?|Tahun ?)([12lI][\dOolI ]{3,5})', re.I)
NOMOR = {kunci(n): n for n in KAT if kunci(n)}

def kutipan(s):
    """Peraturan yang disebut dalam kalimat, urut: (posisi, nomor katalog atau teks apa adanya)."""
    for m in KUTIP.finditer(s):
        jenis = next((v for k, v in JENIS.items() if k.lower() == (m[1] or m[2]).lower()), 'PP')
        n, t = m[3].translate(ANGKA).replace(' ', ''), m[4].translate(ANGKA).replace(' ', '')[:4]
        if n.isdigit() and t.isdigit(): yield m.start(), NOMOR.get((jenis, int(n), int(t)), f'{jenis} {int(n)} TAHUN {t}')

def muat(nomor, bersih=True):
    r = KAT.get(nomor)
    if not r or not r['naskah'] or 'sdsn' in r['naskah']: return None
    f = D / r['naskah']; L = f.read_text().split('\n')
    if bersih: L = [l for l in L if not l.startswith((TANDA, RINGKAS, GUGUR))]
    return f, L

def batang(L):
    """Nomor baris awal naskah dan awal penjelasan/lampiran."""
    a = next(i for i, l in enumerate(L) if l.startswith('## Naskah')) + 1
    b = next((i for i in range(a + 20, len(L)) if re.match(r'## (PENJELASAN|LAMPIRAN|Berkas lain)', L[i]) or re.match(r'^\W*(LAMPIRAN|PENJELASAN)\s*$', L[i])), len(L))
    return a, b

MULAI = re.compile(r'^\W{0,3}(?:(?P<no>\d{1,3}|[a-z]|[lI])\s?[.)]\s*)?(?P<kata>Ketentuan(?! mengenai| lebih| sebagaimana)|Di ?antara|Pasal|Setelah|Sesudah|Beberapa ketentuan|Judul|Mengubah|Menghapus|Menambah|Lampiran|Bagian|BAB|Bab|Paragraf)\b')

def awal(l):
    """Baris ini awal kalimat perubahan? 'Pasal 5 ayat ...' tanpa nomor urut hanyalah sambungan isi pasal."""
    m = MULAI.match(l)
    return m if m and (m['no'] or m['kata'] not in ('Pasal', 'Bagian', 'BAB', 'Bab', 'Paragraf', 'Judul')) else None

def angka(x):
    """'SOA' menjadi 50A, '4l' menjadi 41. Angka Romawi (pasal penutup peraturan pengubah) menjadi None."""
    x = x.replace(' ', '')
    if re.fullmatch(r'[IVXl]+', x): return None
    h = x[-1] if x[-1] in 'ABCDEF' else ''
    b = (x[:-1] if h else x).translate(str.maketrans('lIOS', '1105'))
    return b + h if b.isdigit() and 0 < int(b) < 500 else None

def pernyataan(L, a, b):
    """Kalimat perubahan: (baris, teks)."""
    i = a
    while i < b:
        l = L[i].lstrip('# ')
        if awal(l) and not L[i].startswith('### '):
            s = l; j = i + 1
            while j < min(b, i + (45 if 'Peraturan' in s else 14)) and not re.search(r'sehingga|sebagai berikut|berbunyi|dihapus\s*[.;]|dihapus\s*$|diubah\s*[.;]|\btetap\b', s) and not (j > i + 1 and (awal(L[j].lstrip('# ')) or {'no': None})['no']):
                s += ' ' + L[j].lstrip('# ').strip(); j += 1
            s = re.sub(r'\s+', ' ', re.sub(r'(?<=\w)- (?=[a-z])', '', s))
            if re.search(r'\b(diubah|dihapus|disisip|ditambah|dicabut|menghapus|mengubah)', s, re.I): yield i, s; i = max(i + 1, j - 1); continue
        i += 1

def rentang(s):
    """Nomor pasal dalam kalimat, termasuk 'Pasal 217 sampai dengan Pasal 225'."""
    out = []
    for m in re.finditer(P + r'(?: sampai dengan ' + P + ')?', s):
        x, y = angka(m[1]), angka(m[2]) if m[2] else None
        if x: out += [str(k) for k in range(int(x), int(y) + 1)] if y and y.isdigit() and x.isdigit() and 0 < int(y) - int(x) < 300 else [x]
    return list(dict.fromkeys(out))

def urai(s):
    """[(tindakan, pasal)] dari satu kalimat perubahan. Pasal 'Lampiran' bila yang berubah lampirannya."""
    s = re.sub(r'^\W{0,3}(\d{1,3}|[a-z]|[lI])\s?[.)]\s*', '', s); utuh = s
    if s.startswith('Beberapa ketentuan'): return []
    s = re.split(r'\bsehingga\b|\bsebagai berikut\b|\bberbunyi\b|\bmenjadi sebagaimana\b', s)[0]
    if re.match(r'(Mengubah |Ketentuan (dalam )?)?(Lampiran|Huruf [A-Z])', s): return [('diubah', 'Lampiran')]
    if re.match(r'(Judul|BAB|Bab|Bagian|Paragraf)', s): return []
    m = re.search(r'(disisipkan|ditambahkan)\b.*?\bpasal\b,?.*?(yakni|yaitu|menjadi)(.*)', s)
    if m:
        # hasil pindai: 'di antara Pasal 44A dan Pasal 45 ... Pasal 448' berarti 44B
        d = re.search(r'antara Pasal (\d+)', s)
        return [('disisipkan', x[:-1] + 'B' if d and x == d[1] + '8' else x) for x in rentang(m[3])]
    m = re.match(r'(?:Ketentuan )?((?:' + P.replace('(', '(?:', 1) + r'(?:,? dan |, | sampai dengan |))+)\s*dihapus', s)
    if m: return [('dihapus', x) for x in rentang(m[1])]
    if re.search(r'diubah|dihapus|disisip|ditambah|Mengubah|menambah', s):
        t = rentang(re.split(r'\b(?:Peraturan|Undang-Undang|Keputusan)\b', s)[0]) or rentang((re.findall(r'sehingga (?:ketentuan )?(Pasal.{1,6})', utuh) or [''])[0])
        return [('diubah', x) for x in t]
    return []

def perubahan(y, utama):
    """Perubahan yang dibuat peraturan y. `utama` dipakai bila kalimatnya tidak menyebut peraturan mana yang diubah."""
    m = muat(y)
    if not m: return None
    f, L = m; a, b = batang(L); kini = utama; hasil = []
    mulai = next((i for i in range(a, b) if re.match(r'^\W*(MEMUTUSKAN|Menetapkan)', L[i])), a)
    for i, s in pernyataan(L, mulai, b):
        # 'Ketentuan Pasal 14 dalam Peraturan X ... diubah' atau 'Beberapa ketentuan dalam Peraturan X ... diubah sebagai berikut'
        k = re.search(r'\b(dalam|pada|dari|(?:Pasal|ayat|Lampiran|huruf) \(?\w+\)?,?|Lampiran) (?=Peraturan|Undang-Undang|Keputusan)', s)
        if k and re.match(r'^\W{0,3}(\w{1,3}[.)] ?)?(Beberapa|Ketentuan|Mengubah|Di ?antara|Pasal|Lampiran|Setelah|Menambah|Menghapus)', s) and not re.match(r'^\W{0,3}\d{1,3}[.)]', s):
            q = next(kutipan(s[k.start():]), None)
            if q: kini = q[1]
        if kini and kini != y: hasil += [(kini, t, p, i + 1, s) for t, p in rapikan(urai(s))]
    return f, L, hasil

def rapikan(U):
    """'36A, 368' hasil pindai berarti 36A dan 36B; '28' setelah 2A berarti 2B."""
    out = []
    for t, p in U:
        d = re.match(r'(\d+)A$', out[-1][1]) if out else None
        if t == 'disisipkan' and d and p == d[1] + '8': p = d[1] + 'B'
        if (t, p) not in out: out.append((t, p))
    return out

def sisa(y):
    """Kalimat perubahan yang tidak terurai."""
    f, L = muat(y); a, b = batang(L); k = next((i for i in range(a, b) if re.match(r'^\W*(MEMUTUSKAN|Menetapkan)', L[i])), a)
    return [(i + 1, s) for i, s in pernyataan(L, k, b) if not urai(s) and not re.search('Beberapa ketentuan', s) and re.match(r'^\W{0,3}\d', s) and not re.search(r'(Bagian|BAB) .*dihapus|Judul', s)]

TINGKAT = {'UU': 0, 'PERPU': 0, 'PP': 1, 'PERPRES': 2, 'PMK': 3, 'KMK': 3}
tingkat = lambda n: TINGKAT.get((kunci(n) or ['PER'])[0], 4)

def cabutan(y):
    """Pencabutan di pasal penutup: (peraturan, pasal atau None bila seluruhnya, 'dicabut' atau 'dicabut sebagian')."""
    f, L = muat(y); a, b = batang(L); T = re.sub(r'\s+', ' ', ' '.join(L[a:b]).replace('### ', ''))
    out = []
    for m in re.finditer(r'(?:dicabut|ditarik)? ?(?:dan|serta|/) ?dinyatakan tidak berlaku|dinyatakan tidak berlaku', T):
        # 'Pada saat ... mulai berlaku, X dan Y dicabut' atau '... dicabut dan dinyatakan tidak berlaku: 1. X; 2. Y'
        d = T.rfind('ada saat Peraturan', 0, m.start()); d = max(d, 0) if d > m.start() - 60000 else m.start() - 600
        h = m.end(); e = re.search(r'(?<=[.;]) ?(?:Pasal \d+|Peraturan (?:Menteri|Pemerintah|Direktur Jenderal|Presiden)? ?ini mulai berlaku|Agar setiap orang)', T[h:h + 60000]) if T[h:h + 3].strip()[:1] in (':', ',') else None
        w = T[d:h] + (T[h:h + e.start()] if e else '')
        # setiap butir dipisah titik koma; dalam satu butir hanya peraturan pertama yang dicabut, sisanya riwayat perubahannya
        for butir in re.split(r';|\bmulai berlaku ?[,:]|tidak berlaku ?:', w):
            q = next(kutipan(butir), None)
            if not q or re.search(r'tetap berlaku|masih (tetap )?berlaku|sepanjang tidak bertentangan', butir): continue
            if tingkat(q[1]) < tingkat(y) or q[1] == y: continue
            muka = re.sub(r'^.*mulai berlaku ?[,:]?|^\W*(dan )?\w{1,3}\. ', '', butir[:q[0]]).strip()
            # 'Pasal 5 ayat (3) dan Pasal 7 dalam' tepat sebelum nama peraturan
            d = re.search(r'((?:(?:Pasal|ayat|huruf|angka) \(?\w+\)?|\d+[A-Z]?|sampai dengan|dan/atau|dan|serta|ketentuan|,| )+?)(?:dalam|pada|dari)? ?$', muka, re.I)
            ps = rentang(re.sub(r'(Pasal \d+[A-Z]?) dan (?=\d)', r'\1 dan Pasal ', d[1])) if d else []
            if ps: out += [(q[1], p, 'dicabut sebagian' if re.search(r'ayat|huruf|angka', d[1]) else 'dicabut') for p in ps]
            elif len(muka) < 25 or re.fullmatch(r'(terhadap|ketentuan|maka|dan|serta|bahwa|semua|\W|\w\.|\d+\.)*', muka, re.I): out.append((q[1], None, 'dicabut sebagian' if 'sepanjang' in butir[q[0]:] else 'dicabut'))
    return list(dict.fromkeys(out))

def judul_pasal(nomor, L):
    """{pasal: baris} milik peraturan itu sendiri, bukan pasal peraturan lain yang dikutip di dalamnya."""
    a, b = batang(L); H = [(i, m[1]) for i in range(a, b) if (m := re.match(r'### Pasal (\S+)$', L[i]))]
    if any(p == 'II' for _, p in H): return {}
    out = {}; akhir = 0; pengubah = any('Beberapa ketentuan dalam' in l for l in L[a:b]) or sum(1 for _, p in H if p == '1') > 1
    for i, p in H:
        m = re.match(r'(\d+)([A-Z]*)$', p)
        if not m or p in out: continue
        if pengubah and not (int(m[1]) == akhir + 1 and not m[2]): continue
        out[p] = i; akhir = int(m[1])
    return out

BAGIAN = [('UU 6 TAHUN 1983', 'KUP'), ('UU 7 TAHUN 1983', 'PPh'), ('UU 8 TAHUN 1983', 'PPN'), ('UU 12 TAHUN 1985', 'PBB'), ('UU 10 TAHUN 2020', 'Bea Meterai')]

def sdsn():
    """Pasal UU KUP, PPh, PPN, PBB dari naskah gabungan. Bea Meterai punya naskah sendiri."""
    f = D / 'naskah/uu/sdsn-perpajakan-2023.md'; L = f.read_text().split('\n')
    m = [i for i, l in enumerate(L) if l.startswith('SUSUNAN DALAM SATU NASKAH')] + [next(i for i, l in enumerate(L) if i > 13000 and 'NOMOR 10 TAHUN 2020' in l)]
    for (n, _), a, b in zip(BAGIAN, m, m[1:]):
        lihat = set()
        for i in range(a, b):
            q = re.match(r'### Pasal (\d+[A-Z]*)$', L[i])
            if q and q[1] not in lihat:
                lihat.add(q[1]); isi = ' '.join(L[i + 1:i + 5]).strip()
                yield n, q[1], 'dihapus' if re.match(r'\W*(\(\d\) )?Dihapus', isi, re.I) else 'berlaku', i + 1

def semua():
    """Semua perubahan, urut tanggal ditetapkan: (peraturan, pasal, perubahan, oleh, tanggal, baris kalimatnya)."""
    ubah = collections.defaultdict(list); out = []; kosong = []
    for r in HUB:
        if r['hubungan'] == 'diubah dengan': ubah[r['peraturan_lain']].append(r['peraturan'])
        if r['hubungan'] == 'mengubah': ubah[r['peraturan']].append(r['peraturan_lain'])
    A = {(y, x) for y in ubah for x in ubah[y]}
    for y, S in ubah.items():
        S = [x for x in dict.fromkeys(S) if x != y]
        tgl = KAT.get(y, {}).get('ditetapkan', '')
        if not muat(y):
            if 'sdsn' not in KAT.get(y, {}).get('naskah', ''): kosong += [(x, y, 'naskahnya tidak ada di sini') for x in S]
            continue
        X = [x for x in S if not any((x, z) in A for z in S if z != x)] or S
        h = perubahan(y, X[0])[2] if X else []
        out += [(x, p, t, y, tgl, i) for x, t, p, i, s in h]
        kosong += [(x, y, 'belum terurai: ' + z[:80]) for i, z in sisa(y) for x in X[:1]]
        if not h: kosong += [(x, y, 'belum terurai') for x in X]
    for y in KAT:
        if muat(y): out += [(x, p, t, y, KAT[y]['ditetapkan'], '') for x, p, t in cabutan(y) if p and x != y]
    out = [(x, {('UU 6 TAHUN 1983', '448'): '44B'}.get((x, p), p), *z) for x, p, *z in out]  # salah baca hasil pindai
    out.sort(key=lambda r: r[4])
    return list({(r[0], r[1], r[2].split()[0], r[3]): r for r in out}.values()), kosong

def urutan(p): m = re.match(r'(\d+)(.*)', p); return (int(m[1]), m[2]) if m else (999, p)

def ringkas(P):
    """['217','218','219','340'] menjadi '217-219, 340'."""
    out = []
    for p in sorted(set(P), key=urutan):
        if out and p.isdigit() and out[-1][1].isdigit() and int(p) == int(out[-1][1]) + 1: out[-1][1] = p
        else: out.append([p, p])
    return ', '.join(a if a == b else f'{a}-{b}' for a, b in out)

def status_salah():
    """Peraturan yang menurut JDIH masih berlaku, padahal naskah peraturan yang lebih baru mencabut seluruhnya."""
    out = {}
    for y in KAT:
        if not muat(y): continue
        for x, p, t in cabutan(y):
            if p is None and t == 'dicabut' and x in KAT and KAT[x]['status'] != 'tidak berlaku' and KAT[y]['ditetapkan'] > KAT[x]['ditetapkan']: out[x] = y
    # peraturan 'Perubahan atas ...' tidak hidup sendiri: gugur bersama semua peraturan yang diubahnya
    lagi = True
    while lagi:
        lagi = False
        for x, r in KAT.items():
            S = {h['peraturan_lain'] for h in HUB if h['peraturan'] == x and h['hubungan'] == 'mengubah'}
            if r['status'] != 'tidak berlaku' and x not in out and x not in UU_SDSN and S and r['judul'].startswith('Perubahan') and all(z in out or KAT.get(z, {}).get('status') == 'tidak berlaku' for z in S):
                out[x] = next((out[z] for z in S if z in out), next((KAT[z]['dicabut_oleh'] for z in S), '')); lagi = True
    return out

if __name__ == '__main__':
    # 0. koreksi status: disimpan terpisah supaya jelas mana yang berbeda dari JDIH
    fk = D / 'koreksi_status.csv'; kor = {r['peraturan']: r for r in csv.DictReader(open(fk))} if fk.exists() else {}
    for x, y in status_salah().items():
        kor[x] = {'peraturan': x, 'status_jdih': KAT[x]['status'], 'status': 'tidak berlaku', 'karena': y or 'peraturan yang diubahnya sudah dicabut'}
    W = csv.DictWriter(open(fk, 'w'), ['peraturan', 'status_jdih', 'status', 'karena'], lineterminator='\n'); W.writeheader(); W.writerows(kor[k] for k in sorted(kor))
    for x, r in kor.items(): KAT[x].update(status='tidak berlaku', dicabut_oleh=r['karena'] if r['karena'] in KAT else KAT[x]['dicabut_oleh'])
    W = csv.DictWriter(open(D / 'katalog.csv', 'w', newline=''), list(next(iter(KAT.values())))); W.writeheader(); W.writerows(KAT.values())
    U, K = semua(); per = collections.defaultdict(list)
    for r in U: per[r[0]].append(r)
    # 1. catatan di naskah lama
    for n, r in KAT.items():
        m = muat(n)
        if not m: continue
        f, L = m; J = judul_pasal(n, L); akhir = {x[1]: x for x in per[n]}; sisip = {}
        for p, x in akhir.items():
            if p in J:
                g = KAT[x[3]]['naskah']; t = f'[{x[3]}]({pathlib.PurePosixPath("..") / pathlib.PurePosixPath(g).relative_to("naskah")})'
                sisip[J[p]] = TANDA + f'{x[2] if x[2] != "disisipkan" else "diubah"}** oleh {t}, ditetapkan {x[4]}.' + (' Bunyi terbarunya ada di sana.' if x[2] == 'diubah' else '')
        a = batang(L)[0] - 1; kata = collections.defaultdict(list)
        for x in per[n]: kata[(x[3], x[2])].append(x[1])
        z = [f'{t} oleh {y}: ' + ('Pasal ' if ringkas(P) != 'Lampiran' else '') + ringkas(P) for (y, t), P in kata.items()]
        z += sorted({f'{y} juga mengubah peraturan ini, {k}, cek manual' for x, y, k in K if x == n})
        if n in kor: L = [re.sub(r'^status: .*', 'status: tidak berlaku', l) if i < 15 else l for i, l in enumerate(L)]
        B = []
        for i, l in enumerate(L):
            B.append(l)
            if i == a and z: B.append(RINGKAS + '.** ' + '; '.join(z) + '.')
            if i == a and n in kor: B.append(GUGUR + f'.** Karena: {kor[n]["karena"]}. JDIH masih menulis "{kor[n]["status_jdih"]}".')
            if i in sisip: B.append(sisip[i])
        f.write_text('\n'.join(B))
    # 2. daftar, dengan nomor baris setelah catatan dipasang
    J = {n: (m[0], m[1], judul_pasal(n, m[1])) for n in KAT if (m := muat(n, False))}
    def letak(x):
        if x[2] not in ('diubah', 'disisipkan') or x[3] not in J: return '', ''
        f, L, _ = J[x[3]]; c = f'### Pasal {x[1]}'
        kal = [i for i, l in enumerate(L) if l == c]; dekat = muat(x[3])[1][int(x[5]) - 1] if x[5] else None
        mulai = next((i for i, l in enumerate(L) if l == dekat and i >= int(x[5]) - 1), 0) if x[5] else 0
        i = next((i for i in kal if i >= mulai), None)
        return KAT[x[3]]['naskah'], (i if i is not None else mulai) + 1
    W = csv.writer(open(D / 'perubahan.csv', 'w'), lineterminator='\n'); W.writerow('peraturan pasal perubahan oleh ditetapkan naskah_baru baris'.split())
    for x in sorted(U, key=lambda x: (x[0], urutan(x[1]), x[4])): W.writerow([*x[:5], *letak(x)])
    W = csv.writer(open(D / 'pasal.csv', 'w'), lineterminator='\n'); W.writerow('peraturan pasal status oleh ditetapkan naskah baris'.split()); c = collections.Counter()
    for n, p, st, i in sdsn(): W.writerow([n, p, st, '', '', 'naskah/uu/sdsn-perpajakan-2023.md', i]); c[st] += 1
    for n, (f, L, JP) in J.items():
        akhir = {x[1]: x for x in per[n]}
        for p in sorted(set(JP) | {p for p in akhir if p != 'Lampiran'}, key=urutan):
            x = akhir.get(p); g, i = letak(x) if x else ('', '')
            if not g: g, i = (KAT[n]['naskah'], JP[p] + 1) if p in JP else (KAT[n]['naskah'], '')
            st = 'dicabut' if KAT[n]['status'] == 'tidak berlaku' else 'berlaku' if not x else x[2]
            W.writerow([n, p, st, x[3] if x else '', x[4] if x else '', g, i]); c[st] += 1
    print(len(U), 'perubahan;', dict(c)); print(len(K), 'perlu cek manual'); [print('  ', *k) for k in K if KAT.get(k[0], {}).get('naskah') and k[0] not in UU_SDSN]
