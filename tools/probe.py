"""Einmaliger Test: Was liefert Vinted gerade? Speichert nur eine kurze, bereinigte Zusammenfassung."""
import os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import agent
out = []
def w(*a): out.append(' '.join(str(x) for x in a))
def clean(s): return re.sub(r'[A-Za-z0-9_\-]{24,}', '<lang>', s)
for path in ['/', '/catalog?search_text=ralph+lauren+cable+knit&order=newest_first&currency=EUR', '/catalog?search_text=ralph+lauren+cable+knit']:
    try:
        req = urllib.request.Request(agent.BASE + path, headers={'User-Agent': agent.UA, 'Accept': 'text/html', 'Accept-Language': 'de-AT,de;q=0.9'})
        r = urllib.request.urlopen(req, timeout=30); body = r.read(); status = r.status; final = r.geturl()
    except urllib.error.HTTPError as e:
        body = e.read(); status = e.code; final = path
    except Exception as e:
        w('FEHLER', path, repr(e)); continue
    try:
        import gzip; body = gzip.decompress(body)
    except Exception: pass
    h = body.decode('utf-8', 'replace')
    w('\n===', path, 'status', status, 'final', final, 'len', len(h))
    w('title', re.findall(r'<title[^>]*>([^<]{0,150})', h)[:1])
    for k in ['grid-item', 'product-item-id', 'overlay-link', 'datadome', 'captcha', 'Session refresh', 'Just a moment', 'challenge', 'cf-', 'blocked', '__NEXT_DATA__', 'next_f', 'catalog-items', 'new-item-box']:
        w('  ', k, h.count(k))
    w('anfang', clean(re.sub(r'\s+', ' ', h[:600])))
try:
    html = agent.vinted_get('/catalog?search_text=ralph+lauren+cable+knit&order=newest_first&currency=EUR')
    w('\nagent.vinted_get: len', len(html), 'karten', len(agent.parse_catalog(html)))
except Exception as e:
    w('\nagent.vinted_get FEHLER', repr(e))
os.makedirs('debug', exist_ok=True)
open('debug/summary.txt', 'w').write('\n'.join(out) + '\n')
