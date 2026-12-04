"""Independent map and resource checks; no dependency on authoring/search helpers."""
from pathlib import Path
import csv, itertools, json, re

ROOT = Path(__file__).resolve().parents[2]
base = ROOT / 'docs/kurikulum/kelas-04-sd/bank-soal/ipas'
maps = next(base.glob('06-*'))
models = json.loads((maps / 'VERIFIKASI-PETA.json').read_text())['models']
rows = list(csv.DictReader((maps / 'impor.csv').open(encoding='utf-8-sig')))
origins = json.loads((maps / 'ASAL-BUTIR.json').read_text())
checks = []

def point(s):
    return (ord(s[0]) - 65, int(s[1:]) - 1)

def network(m, opened=None):
    blocked = {point(s) for s in m['blocked'] if s != opened}
    nodes = [(x, y) for x in range(m['cols']) for y in range(m['rows'])
             if (x, y) not in blocked]
    edges = {a: [b for b in nodes if abs(a[0]-b[0])+abs(a[1]-b[1]) == 1]
             for a in nodes}
    distance = {(a, b): (0 if a == b else 1 if b in edges[a] else 999)
                for a in nodes for b in nodes}
    for k in nodes:
        for a in nodes:
            for b in nodes:
                distance[a, b] = min(distance[a, b], distance[a, k] + distance[k, b])
    return edges, distance

for m in models:
    g, d = network(m)
    start, target, post = map(point, [m['start'], m['target'], m['post']])
    length = d[start, target]
    paths = []
    def visit(path):
        if path[-1] == target:
            paths.append(path)
            return
        for q in g[path[-1]]:
            if q not in path and len(path) + d[q, target] == length:
                visit(path + [q])
    visit([start])
    assert length == m['distance'] and len(paths) == m['shortest_paths']
    via = d[start, post] + d[post, target]
    assert via == m['via_post_distance']
    _, opened_distance = network(m, m['opened'])
    after = opened_distance[start, target]
    assert after == m['after_open_distance']
    material_rows = [rows[o['number']-1] for o in origins
                     if o.get('design') == 'peta-' + m['map']]
    assert len(material_rows) == 5
    answers = [r[r['kunci'].lower()] for r in material_rows]
    assert answers[0] == f"{length*m['unit_m']} m"
    assert answers[1] == str(len(paths))
    assert answers[2] == f"{via*m['unit_m']} m"
    assert answers[4] == f"{after*m['unit_m']} m"
    route_row = material_rows[3]
    for option in 'abcd':
        route = list(map(point, re.findall(r'[A-E][1-5]', route_row[option])))
        valid = (route[0] == start and route[-1] == target and
                 len(route)-1 == length and
                 all(a in g and b in g[a] for a, b in zip(route, route[1:])))
        assert valid == (option == route_row['kunci'].lower())
    checks.append({'map': m['map'], 'method': 'Floyd–Warshall + independent path enumeration',
                   'minimum_edges': length, 'shortest_paths_enumerated': len(paths),
                   'via_post_edges': via, 'after_open_edges': after,
                   'five_keys_and_route_distractors_verified': True})

# Exhaustive checks for new resource puzzles, independent of prose explanations.
allocations = [(a,b,c) for a in range(2,13) for b in range(2,13)
               for c in range(2,13) if a+b+c == 12 and a % 2 == 0 and a < b < c]
assert allocations == [(2,3,7), (2,4,6)]
weeks = [w for w in itertools.product([7,9], repeat=3) if 20+3*5-sum(w) == 10]
assert weeks == [(7,9,9), (9,7,9), (9,9,7)]
containers = [(a,b) for a in range(3) for b in range(5) if 19 <= 5*a+3*b <= 20]
assert containers == [(2,3)]
forms = 'CSRG'
needs = list(itertools.combinations(forms,2))
cover = [c for n in range(5) for c in itertools.combinations(forms,n)
         if all(set(c) & set(need) for need in needs)]
minimum = min(map(len,cover))
assert minimum == 3 and sum(len(c) == minimum for c in cover) == 4
assert (14+12-(24-4),14-(14+12-(24-4))) == (6,8)
extra = {'seed_allocations': allocations, 'weekly_orders': weeks,
         'water_container_choices': containers, 'sensory_forms_minimum': minimum,
         'sensory_minimum_combinations': [c for c in cover if len(c) == minimum],
         'overlap_both': 6, 'card_only': 8}
report = {'date':'2026-11-17', 'status':'passed', 'maps':checks,
          'new_resource_and_sensory_puzzles':extra,
          'scope':'Verifikasi hitungan dan kelengkapan pilihan; bukan pengganti pembacaan semantik semua soal.'}
(base / 'VERIFIKASI-INDEPENDEN.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
