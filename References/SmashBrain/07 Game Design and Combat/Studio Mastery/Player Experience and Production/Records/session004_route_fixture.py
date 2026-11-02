from pathlib import Path
from collections import deque
from datetime import datetime, timezone
import json,html

R=Path(__file__).resolve().parent
positions={'Arrival':(100,200),'Approach':(300,200),'Gate':(500,200),'Objective':(700,200),'Flank':(350,380),'Return':(650,380)}
base=[('Arrival','Approach'),('Approach','Flank'),('Flank','Return'),('Return','Objective')]
gate=[('Approach','Gate'),('Gate','Objective')]
def path(edges,start,end):
    adjacency={k:[] for k in positions}
    for a,b in edges:adjacency[a].append(b);adjacency[b].append(a)
    q=deque([[start]]);seen={start}
    while q:
        p=q.popleft()
        if p[-1]==end:return p
        for n in adjacency[p[-1]]:
            if n not in seen:seen.add(n);q.append(p+[n])
    return None
cases=[]
for name,edges in [('gate_closed',base),('gate_open',base+gate),('faulty_return_removed',base[:-1])]:
    p=path(edges,'Arrival','Objective')
    cases.append(dict(case=name,edges=edges,route=p,reachable=p is not None,hops=None if p is None else len(p)-1))
assert cases[0]['hops']==4
assert cases[1]['hops']==3
assert cases[2]['reachable'] is False
receipt=dict(executed_utc=datetime.now(timezone.utc).isoformat(),fixture_kind='original synthetic unweighted undirected graph',units='edge count only; not distance, time, safety or fun',actual_game_data=False,game_api_calls=False,claude_trials=0,cases=cases,checks_passed=3,limits=['Chosen node positions are diagram layout only, not physical coordinates.','No collision, line of sight, cost, camera, flight, animation or network behavior is simulated.','Fixture mutations are local JSON data, not a live map.','No shortest-hop route is recommended as necessarily the most useful player route.'])
(R/'session004-route-results.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520">','<rect width="900" height="520" fill="#161b22"/>','<style>text{font-family:Arial,sans-serif;fill:#edf2f7} .node{fill:#283342;stroke:#ccd6e0;stroke-width:2}</style>','<text x="32" y="42" font-size="24">Synthetic route fixture — topology only</text>','<text x="32" y="72" font-size="15">Solid: base route. Dashed: connections added when the gate opens.</text>']
for a,b in base+gate:
    x1,y1=positions[a];x2,y2=positions[b]
    extra=' stroke-dasharray="10 8"' if (a,b) in gate else ''
    col='#e6b450' if (a,b) in gate else '#67c2a5'
    svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="5"{extra}/>')
for name,(x,y) in positions.items():
    svg.append(f'<circle cx="{x}" cy="{y}" r="46" class="node"/><text x="{x}" y="{y+5}" font-size="15" text-anchor="middle">{html.escape(name)}</text>')
svg+=['<text x="32" y="470" font-size="15">No scale, timing, visibility, collision, flight or player-quality conclusion.</text>','</svg>']
(R/'session004-route-diagram.svg').write_text('\n'.join(svg),encoding='utf-8')
print(json.dumps(receipt,indent=2))
