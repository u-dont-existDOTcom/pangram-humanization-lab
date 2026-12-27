# articles by known human writers from the last weeks, so that no detector can have learned them.   python3 fresh.py list
import glob, html, json, re, sys, email.utils, datetime as dt
import xml.etree.ElementTree as ET
A = '{http://www.w3.org/2005/Atom}'; C = '{http://purl.org/rss/1.0/modules/content/}encoded'
def plain(h):
    h = re.sub(r'(?is)<(script|style|figure|pre|table|blockquote).*?</\1>', '', h); h = re.sub(r'(?i)</(p|h\d|li|div)>|<br\s*/?>\s*<br\s*/?>', '\n\n', h); h = html.unescape(re.sub(r'<[^>]+>', '', h)); return '\n\n'.join(' '.join(p.split()) for p in h.split('\n\n') if p.strip())
def day(s):
    try: return email.utils.parsedate_to_datetime(s).date().isoformat()
    except Exception: return (s or '')[:10]
L = []
for f in glob.glob('fresh/*.xml'):
    try: r = ET.fromstring(open(f, 'rb').read())
    except Exception as e: print('unreadable', f, str(e)[:60]); continue
    for i in list(r.iter('item')) + list(r.iter(A + 'entry')):
        g = lambda *t: next((i.find(x).text for x in t if i.find(x) is not None and i.find(x).text), '')
        l = i.find(A + 'link'); L.append(dict(site=f[6:-4], date=day(g('pubDate', A + 'published', A + 'updated')), title=g('title', A + 'title'), url=g('link') or (l.get('href') if l is not None else ''), text=plain(g(C, A + 'content', 'description', A + 'summary'))))
L = sorted((x for x in L if x['date'] >= '2026-11-25' and len(x['text'].split()) >= 300), key=lambda x: (x['site'], x['date'])); json.dump(L, open('fresh/all.json', 'w'), ensure_ascii=False)
for n, x in enumerate(L): print(n, x['site'][:22], x['date'], len(x['text'].split()), '|', x['title'][:70], '|', ' '.join(x['text'].split()[:22]))
