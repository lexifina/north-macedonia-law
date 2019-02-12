"""Write ustav/amandmani/: the texts of Amendments I-XXXVI to the Constitution as separately published.

    python -X utf8 tools/constitution/amandmani.py [--write] [--sobranie FILE] [--ustavensud FILE]

Sources (text layers of the PDFs, read with pypdfium2):
  - Amendments I-XXXII: Собрание на Република Северна Македонија, "Устав на Република Македонија со амандманите"
    https://www.sobranie.mk/WBStorage/Files/UstavnaRmizmeni.pdf (pages 24-36 hold the promulgation decisions and
    the amendments as adopted).
  - Amendments XXXIII-XXXVI (2019; Службен весник на Република Македонија бр. 6/19): Уставен суд на Република Северна
    Македонија, consolidated edition printing every amendment beside the provision it changes,
    https://ustavensud.mk/wp-content/uploads/2024/09/Устав-на-Република-Северна-Македонија.pdf
Each amendment's text is taken from its heading "АМАНДМАН N" to the end of its last point; lines are joined into
paragraphs (a new paragraph at each numbered point and after a line ending in '.', ':' or ';'); words printed
letter-spaced are closed up, soft hyphens removed, and a Latin 'a' inside a Cyrillic word replaced by 'а'.
The run checks that every paragraph written occurs in the source text (whitespace normalised) and prints "N/N match".
With --write it writes ustav/amandmani/amandman-NN.md (run from the repository root).
"""
import json, os, re, sys, urllib.request

SOBRANIE = 'https://www.sobranie.mk/WBStorage/Files/UstavnaRmizmeni.pdf'
USTAVENSUD = ('https://ustavensud.mk/wp-content/uploads/2024/09/'
              '%D0%A3%D1%81%D1%82%D0%B0%D0%B2-%D0%BD%D0%B0-%D0%A0%D0%B5%D0%BF%D1%83%D0%B1%D0%BB%D0%B8%D0%BA%D0%B0-'
              '%D0%A1%D0%B5%D0%B2%D0%B5%D1%80%D0%BD%D0%B0-%D0%9C%D0%B0%D0%BA%D0%B5%D0%B4%D0%BE%D0%BD%D0%B8%D1%98%D0%B0.pdf')
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII',
         'XVIII', 'XIX', 'XX', 'XXI', 'XXII', 'XXIII', 'XXIV', 'XXV', 'XXVI', 'XXVII', 'XXVIII', 'XXIX', 'XXX', 'XXXI',
         'XXXII', 'XXXIII', 'XXXIV', 'XXXV', 'XXXVI']
CYR = 'А-ШЃЌЉЊЏЅЈа-шѓќљњџѕј'


def layer(path, first=1):
    import pypdfium2 as pdfium
    d = pdfium.PdfDocument(path)
    t = '\n'.join(d[i].get_textpage().get_text_range() for i in range(first - 1, len(d)))
    d.close()
    return t.replace('\r', '')


def fetch(url, path):
    if path and os.path.exists(path):
        return path
    p = os.path.join(os.environ.get('TEMP', '/tmp'), os.path.basename(url.split('/')[-1])[:40] + '.pdf')
    data = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=300).read()
    open(p, 'wb').write(data)
    return p


def clean(t):
    t = t.replace('￾', '').replace('­', '')
    t = re.sub(r'(?<!\S)(?:[%s] ){2,}[%s](?!\S)' % (CYR, CYR), lambda m: m.group(0).replace(' ', ''), t)
    return re.sub(r'(?<=[%s])a(?=[%s])' % (CYR, CYR), 'а', t)


def sobranie_amendments(t):
    out, cur = {}, None
    rom = r'(X{0,3}(?:IX|IV|V?I{0,3}))'
    for l in t.split('\n'):
        s = l.strip()
        m = re.fullmatch(r'АМАНДМАН ' + rom, s)
        if m and m.group(1):
            out[m.group(1)] = cur = []
            continue
        if re.match(r'(Врз основа на член|ОДЛУКА|АМАНДМАН[ИI]|СОБРАНИЕ НА РЕПУБЛИКА|на Уставот на Република Македонија$)', s) \
                or s.startswith('Амандман'):
            cur = None
            continue
        if cur is not None and s:
            cur.append(s)
    return out


def ustavensud_amendment(L, k):
    i = next(n for n, l in enumerate(L) if re.match(r'АМАНДМАН %s \d+\)?\s*$' % k, l.strip())) + 1
    if L[i].strip() == ')':
        i += 1
    out, seen2 = [], False
    for l in L[i:i + 25]:
        s = l.strip()
        if not s:
            continue
        if out and (s.startswith(('*)', 'Член ')) or re.match(r'\d+\) „Службен', s)):
            break
        out.append(s)
        seen2 = seen2 or s.startswith('2. Со овој')
        if s.endswith('Македонија.') and (seen2 or k == 'XXXIII'):
            break
    return out


def paragraphs(lines):
    ps = []
    for s in lines:
        if not ps or re.match(r'\d+\.', s) or re.search(r'[.:;]$', ps[-1]):
            ps.append(s)
        else:
            ps[-1] += ' ' + s
    return [re.sub(r'\s+', ' ', p.replace('1.На', '1. На')).strip() for p in ps]


def main():
    a = sys.argv[1:]
    sp = fetch(SOBRANIE, a[a.index('--sobranie') + 1] if '--sobranie' in a else None)
    up = fetch(USTAVENSUD, a[a.index('--ustavensud') + 1] if '--ustavensud' in a else None)
    s_text = clean(layer(sp, 24))
    u_text = clean(layer(up))
    am = sobranie_amendments(s_text)
    L = u_text.split('\n')
    for k in ROMAN[32:]:
        am[k] = ustavensud_amendment(L, k)
    norm = lambda x: re.sub(r'\s+', '', x)
    srcs = {k: norm(s_text if i < 32 else u_text) for i, k in enumerate(ROMAN)}
    ok = total = 0
    files = {}
    for i, k in enumerate(ROMAN):
        ps = paragraphs(am[k])
        for p in ps:
            total += 1
            ok += norm(p.replace('1. На', '1.На')) in srcs[k] or norm(p) in srcs[k]
        files['amandman-%02d.md' % (i + 1)] = '# Амандман %s\n\n' % k + '\n\n'.join(ps) + '\n'
    print('%d amendments, %d/%d paragraphs match the source text' % (len(files), ok, total))
    if '--write' in a:
        os.makedirs('ustav/amandmani', exist_ok=True)
        for n, c in files.items():
            open(os.path.join('ustav/amandmani', n), 'w', encoding='utf8', newline='\n').write(c)


if __name__ == '__main__':
    main()
