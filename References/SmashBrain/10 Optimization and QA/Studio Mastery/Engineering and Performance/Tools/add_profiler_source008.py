"""Add a bounded professional profiler comparison; no tool installation."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent
section="""## Professional-tool comparison without API substitution

Epic's Timing Insights documentation separately investigates one slow frame and aggregates many frames. It distinguishes inclusive from exclusive duration and exposes callers, callees and invocation counts. This corroborates the accounting questions above, but its UEFN interface and capture format are not Roblox APIs. [Epic Timing Insights](https://dev.epicgames.com/documentation/fortnite/timing-insights-in-fortnite).

For an original comparison exercise, contrast one eight-millisecond invocation with eight one-millisecond invocations over an equivalent observed interval. Equal aggregate work does not imply the same optimization. The former invites examination of one expensive operation; the latter may reward eliminating redundant calls at the caller. Verify the semantic need for each invocation before reducing frequency. In a combat sequence, removing repeated projection updates can change tracking quality even when the total cost looks attractive.

Keep the selected time range and frame population attached to every aggregate. Comparing a quiet range against a contact-heavy range is not evidence that a candidate improved. This extension adds a professional interpretation reference; no Epic application or real profiler capture was operated.

"""
for p in [next(ROOT.glob('EP61 *.md')),ROOT/'Tools'/'write_session008.py']:
    t=p.read_text(encoding='utf-8')
    if section not in t:t=t.replace('## Instrument useful boundaries',section+'## Instrument useful boundaries');p.write_text(t,encoding='utf-8')
p=ROOT/'Records'/'session008-sources.json';d=json.loads(p.read_text(encoding='utf-8'))
url='https://dev.epicgames.com/documentation/fortnite/timing-insights-in-fortnite'
if not any(s['url']==url for s in d['sources']):
    d['sources'].append({'id':'s008-epic-timing-insights','title':'Timing Insights in UEFN','url':url,'source_url':url,'author':'Epic Games documentation','date_published':None,'accessed_utc':'2026-10-25','revision':None,'revision_kind':'Live official documentation; no immutable revision exposed','sections':['Complete returned textual page read; focus Inspect a Frame Spike, Investigate Timer Statistics Across Many Frames, Timers/Callers/Callees panels'],'notes':['EP61'],'review_mode':'Official page body opened and read; screenshots not viewed and application not operated'})
d['unused_discovery_limits']=['Riot Profiling Measurement and Analysis article URL timed out; search snippets not used as evidence.']
p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
print('Added professional profiler interpretation evidence with explicit engine boundary.')

