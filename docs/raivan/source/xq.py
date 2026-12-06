"""Search catalogue rows (stdlib only): python3 xq.py XLSX REGEX [column-letter, default F=Task]. Prints id | code | sub-category | task | flags."""
import re, sys, zipfile, xml.etree.ElementTree as ET
z = zipfile.ZipFile(sys.argv[1]); M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
ss = [''.join(t.text or '' for t in si.iter(M + 't')) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall(M + 'si')] if 'xl/sharedStrings.xml' in z.namelist() else []
pat, fld = re.compile(sys.argv[2], re.I), (sys.argv[3] if len(sys.argv) > 3 else 'F')
for row in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(M + 'row'):
    v = {}
    for c in row.findall(M + 'c'):
        col, t = re.match(r'[A-Z]+', c.get('r')).group(0), c.get('t')
        if t == 'inlineStr':
            v[col] = ''.join(x.text or '' for x in c.iter(M + 't'))
        else:
            e = c.find(M + 'v'); v[col] = None if e is None else (ss[int(e.text)] if t == 's' else e.text)
    if v.get('A') != '#' and pat.search(v.get(fld) or ''):
        print(v.get('A'), '|', v.get('C'), '|', (v.get('E') or '')[:18], '|', (v.get('F') or '')[:130], '|', v.get('K') or '')
