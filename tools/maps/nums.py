# Adds `nums` to every map in public/maps/: the spot of the Proeftoets number for each land, area and water.
# That is the middle of the biggest circle that fits in it: not in a lake, not on a city dot, not under the inset
# or the scale bar. Names keep their own spot (`labels`), which is chosen for the text.
# Run from tools/maps/ after building a map: .venv/bin/python nums.py
import json, re
from pathlib import Path
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
from shapely import maximum_inscribed_circle
MAPS = Path(__file__).parents[2] / 'public' / 'maps'
def poly(d):
    rings = [[tuple(map(float, p.split(','))) for p in re.split('[LZ]', part[1:]) if p] for part in re.findall(r'M[^M]+', d or '')]
    ps = [Polygon(r).buffer(0) for r in rings if len(r) > 2]
    return unary_union(ps) if ps else Polygon()
for f in sorted(MAPS.glob('*.json')):
    m = json.loads(f.read_text())
    keep_free = [poly(m['base'].get('lakes'))] + [Point(p).buffer(10) for p in list(m['cities'].values()) + m['base'].get('dots', [])]
    if m.get('inset'): i = m['inset']; keep_free.append(box(i['x'] - 6, i['y'] - 6, i['x'] + i['w'] + 6, i['y'] + i['h'] + 6))
    if m.get('scalebar'): s = m['scalebar']; keep_free.append(box(s['x'] - 20, s['y'] - 30, s['x'] + s['len'] + 20, s['y'] + 6))
    room = box(12, 12, m['W'] - 12, m['H'] - 12).difference(unary_union(keep_free))
    nums = {}
    for grp in ('countries', 'states', 'waters'):
        for k, d in m[grp].items():
            g = poly(d).intersection(room)
            g = unary_union([p for p in getattr(g, 'geoms', [g]) if p.geom_type in ('Polygon', 'MultiPolygon')])
            if g.is_empty: continue
            c = maximum_inscribed_circle(g, 0.3).coords[0]
            nums[k] = [round(c[0], 1), round(c[1], 1)]
    m['nums'] = nums
    f.write_text(json.dumps(m, separators=(',', ':'), ensure_ascii=False))
    print(f.name, len(nums))
