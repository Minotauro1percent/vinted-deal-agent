"""Einmaliger Test: Aufbau einer Katalog-Karte (bereinigt, nur ein Ausschnitt)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import agent
out = []
def clean(s): return re.sub(r'[A-Za-z0-9_\-]{28,}', '<lang>', s)
h = agent.vinted_get('/catalog?search_text=ralph+lauren+cable+knit&order=newest_first&currency=EUR')
for k, m in enumerate(re.finditer(r'data-testid="grid-item"', h)):
    if k >= 2: break
    out.append(f'\n=== Karte {k}\n' + clean(h[m.start() - 200:m.start() + 3500]))
out.append('\n=== overlay-link Kontext')
for m in list(re.finditer(r'overlay-link', h))[:2]:
    out.append(clean(h[max(0, m.start() - 700):m.start() + 300]))
out.append('\n=== title-Attribute (erste 3)')
out += [clean(t)[:300] for t in re.findall(r'title="([^"]{20,400})"', h)[:3]]
out.append('\n=== aria-labels mit €')
out += [clean(t)[:300] for t in re.findall(r'aria-label="([^"]*€[^"]*)"', h)[:3]]
os.makedirs('debug', exist_ok=True)
open('debug/summary.txt', 'w').write('\n'.join(out) + '\n')
