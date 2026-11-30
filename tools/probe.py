"""Einmaliger Test: funktioniert der neue Katalog-Parser auf echten Seiten? Nur Zusammenfassung."""
import os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import agent
out = []
for q in ['ralph lauren cable knit', 'pull ralph lauren torsade']:
    h = agent.vinted_get(agent.search_url(q, {'maxPrice': 24, 'minPrice': 0}))
    its = agent.parse_catalog(h)
    out.append(f'{q}: {len(its)} Karten, mit Bild {sum(1 for i in its if i["thumb"])}, Beispiel: ' +
               (f"{its[0]['title'][:50]} | {its[0]['brand']} | {its[0]['size']} | {its[0]['condition']} | {its[0]['price']}" if its else '-'))
    time.sleep(4)
if its:
    it = its[0]; time.sleep(4)
    d = agent.fetch_details(it)
    out.append(f"Detail: desc {len(d.get('desc', ''))} Zeichen, Farbe {d.get('color')!r}, Kategorie {d.get('category')!r}, Bild {'ja' if d.get('image') else 'nein'}")
    time.sleep(4)
    f = agent.fetch_item_full(urllib.parse.urlparse(it['url']).path)
    out.append(f"Voll: titel {f['title'][:40]!r}, marke {f['brand']!r}, größe {f['size']!r}, zustand {f['condition']!r}, preis {f['price']}, kat {f['category']!r}")
os.makedirs('debug', exist_ok=True)
open('debug/summary.txt', 'w').write('\n'.join(out) + '\n')
