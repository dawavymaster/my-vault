from pathlib import Path
from urllib.parse import quote, unquote
import re, json, hashlib, datetime

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT.parents[2]
OLD = VAULT / '03 VFX/Non-mesh Production'
notes = sorted(ROOT.glob('[0-9][0-9] *.md'))
assert len(notes) == 12
def rel(path):
    import os
    return quote(os.path.relpath(path, ROOT).replace('\\', '/'), safe='/')
def link(label, path): return f'[{label}]({rel(path)})'
peers = {1:[2,6,12],2:[1,3,7],3:[4,9,12],4:[3,8,11],5:[7,10,12],6:[1,2,7],7:[5,6,9],8:[4,5,11],9:[3,6,7],10:[5,11,12],11:[1,4,8],12:[1,6,10]}
oldlinks = {
1:[('Existing camera tests','03 VFX/R6 Production/Direction and VFX/Camera tests for beams particles and trails.md'),('Shield illusion boundaries','03 VFX/Non-mesh Production/Expansion 02/Design Recipes/02 Shield contact and refraction-like cues.md')],
2:[('Charge recipe','03 VFX/Non-mesh Production/Design Recipes/02 A charge aura that preserves the fighter.md'),('Poison and smoke grammar','03 VFX/Non-mesh Production/Expansion 02/Design Recipes/04 Poison acid and smoke with different visual grammar.md')],
3:[('Surface-frame foundation','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/02 Surface effects need contact frames and missing-hit policies.md'),('Water and frost recipe','03 VFX/Non-mesh Production/Expansion 02/Design Recipes/01 Water momentum and frost deposition.md')],
4:[('Birth versus carrier motion','03 VFX/Non-mesh Production/Engine and Lifecycle/01 Specify particle birth and carrier motion separately.md'),('R6 attachment clock coordination','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/06 Synchronize R6 attachment effects across animation and preview clocks.md')],
5:[('Approved replication intent','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/05 Replicate approved effect intent without trusting cosmetic claims.md'),('Logical timing lab limits','03 VFX/Non-mesh Production/Lab/Logical timing does not guarantee identical rendering.md')],
6:[('Alpha contract','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/01 Texture alpha is a production contract not a glow fix.md'),('Shared lighting ownership','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/03 Own screen feedback lights and highlights without hijacking the scene.md')],
7:[('Cost measurement foundation','03 VFX/Non-mesh Production/Engine and Lifecycle/06 Measure non-mesh cost without erasing the attack.md'),('Accessibility and evidence','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/07 Design accessible impact and record quality evidence.md')],
8:[('Projectile wake recipe','03 VFX/Non-mesh Production/Expansion 02/Design Recipes/03 Projectile wakes and air-pressure intervals.md'),('Beam attachment axes','03 VFX/Non-mesh Production/Engine and Lifecycle/02 Beam paths need attachment axes and texture units.md')],
9:[('Weather recipe foundation','03 VFX/Non-mesh Production/Expansion 02/Design Recipes/06 Weather layers that respect the arena.md'),('Streamed-target readiness','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/04 Prepare assets and streamed targets before the effect deadline.md')],
10:[('Forge contract foundation','03 VFX/Non-mesh Production/Engine and Lifecycle/07 Verify Forge editor runtime and export as separate contracts.md'),('Atlas integrity lab','03 VFX/Non-mesh Production/Expansion 02/Lab/Atlas integrity and temporal sampling counterexamples.md')],
11:[('Trail lifecycle foundation','03 VFX/Non-mesh Production/Engine and Lifecycle/03 Trails preserve history until the lifecycle clears it.md'),('Blade speed recipe','03 VFX/Non-mesh Production/Design Recipes/06 Blade speed contact sparks and ground dust.md')],
12:[('Failure-driven authoring protocol','03 VFX/Non-mesh Production/Expansion 02/Prompts/Claude non-mesh failure-driven authoring protocol.md'),('Accessible impact evidence','03 VFX/Non-mesh Production/Expansion 02/Engine and Lifecycle/07 Design accessible impact and record quality evidence.md')]
}
for n,p in enumerate(notes,1):
    raw=p.read_text(encoding='utf-8').split('\n## Related work\n')[0].rstrip()
    related=[link(notes[i-1].stem[3:],notes[i-1]) for i in peers[n]]
    related += [link(label,VAULT/path) for label,path in oldlinks[n]]
    related += [link('Reference-first creation and visual acceptance',VAULT/'14 Studio Production/Workflows/Reference-first creation and visual acceptance.md'),link('Spatial VFX section index',ROOT/'INDEX.md')]
    if n==3: related.append(link('Inspected ring still, sampled at 190 seconds',OLD/'References/Frames/AdgzWAh_yw8/0190.000.jpg'))
    if n==6: related.append(link('Inspected Beam editor still, sampled at 386 seconds',OLD/'References/Frames/rIXyQ4RAwws/0386.000.jpg'))
    p.write_text(raw+'\n\n## Related work\n\n'+'\n'.join('- '+x for x in related)+'\n',encoding='utf-8')

sources=[
 {'id':'DF01','url':'https://devforum.roblox.com/t/how-particles-follow-the-camera/1329696','topic_id':'1329696','author':'gato_todomenso (River)','kind':'creator problem report','evaluated':'Custom card-facing code exposes a distinction between point-facing and a common view direction; replies are community explanations, not an engine specification.','notes':[1]},
 {'id':'DF02','url':'https://devforum.roblox.com/t/new-procedural-particle-emitter-shapes/1517642','topic_id':'1517642','author':'JaapSuter','kind':'staff announcement, historical','evaluated':'Birth-volume and surface distributions are not volumetric rendering. Old roadmap language is not a current feature guarantee.','notes':[2]},
 {'id':'DF03','url':'https://devforum.roblox.com/t/open-source-persistent-3d-sun-shafts-volumetric-light-system/4906553','topic_id':'4906553','author':'alldaysloth','kind':'creator implementation breakdown','evaluated':'Mesh construction is a useful contrast outside this non-mesh prototype constraint; acknowledged limitations discourage false physical-rendering claims.','notes':[2,12]},
 {'id':'DF04','url':'https://devforum.roblox.com/t/rendering-updates-april-2017/35340/1','topic_id':'35340','author':'zeuxcg','kind':'staff announcement, historical','evaluated':'Sorting explanation supplies historical context; it cannot certify the current renderer or every overlap case.','notes':[6]},
 {'id':'DF05','url':'https://devforum.roblox.com/t/rendering-updates-june-2017/41276','topic_id':'41276','author':'zeuxcg','kind':'staff announcement, historical','evaluated':'Particle light influence and trail-history clarification are historical facts cross-checked against current API documentation.','notes':[6,11]},
 {'id':'DF06','url':'https://devforum.roblox.com/t/allow-simulating-particleemitters-to-a-specific-time/4923758','topic_id':'4923758','author':'Neuroticxs (Ace)','kind':'creator feature request and reported limitation','evaluated':'Requested seeking and seed support are not released capabilities; reported approximation does not reproduce native random particles.','notes':[5]},
 {'id':'DF07','url':'https://devforum.roblox.com/t/making-a-combat-game-with-ranged-weapons-fastcast-may-be-the-module-for-you/133474/1','topic_id':'133474','author':'Xan_TheDragon','kind':'creator library explanation','evaluated':'Versioned projectile simulation claims inform separation of visual path and physics; no installation or local performance conclusion.','notes':[8]},
 {'id':'DF08','url':'https://devforum.roblox.com/t/rain-module-plugin/157190','topic_id':'157190','author':'buildthomas','kind':'creator production breakdown','evaluated':'Camera-relative coverage and occlusion are separate concerns; historical mobile performance claims are not this project\'s measurements.','notes':[9]},
 {'id':'DF09','url':'https://devforum.roblox.com/t/optimized-raycast-rain-module/4835340','topic_id':'4835340','author':'tommc1337','kind':'creator production breakdown and follow-up','evaluated':'Author-reported camera gaps, angled leakage, and splash spread motivate specific edge tests; no package or videos operated.','notes':[9]},
 {'id':'DF10','url':'https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553','additional_url':'https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553?page=2','topic_id':'3867553','author':'zilibobi','kind':'creator tool announcement and serialization discussion','evaluated':'Binary curve and runtime claims require a verified versioned adapter; forum remarks do not define a serialization decoder.','notes':[10]},
 {'id':'DF11','url':'https://devforum.roblox.com/t/arc-a-vfx-animation-plugin/4903133/8','topic_id':'4903133','author':'sevenIIl (saer)','kind':'creator update','evaluated':'Advertised editable conversion and synchronization are unverified here; conversion success requires semantic round-trip evidence.','notes':[10]},
]
for s in sources:
    s['inspection']='Original-post or named-author text read in indexed web result; not a video review. Direct opens for DF02 and DF08 returned a JavaScript challenge; indexed original-post text was available.'
    s['retrieval_date_utc']='2026-10-17'
    s['derived_word_budget']=200
    s['verbatim_quote_words']=0
api=[
 ('ParticleOrientation','https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/enums/ParticleOrientation.yaml','Orientation enum descriptions', [1]),
 ('Beam','https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Beam.yaml','FaceCamera and blending versus light influence', [6,12]),
 ('ParticleEmitter','https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml','TimeScale documented; FastForward absent from inspected public documentation', [5]),
 ('BasePart','https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePart.yaml','Assembly velocity and GetVelocityAtPosition', [4]),
 ('Trail','https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Trail.yaml','MinLength, FaceCamera, Enabled, lifetime/history', [11]),
 ('Camera','https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Camera.yaml','WorldToViewportPoint projection does not establish occlusion', [7]),
 ('Raycasting','https://create.roblox.com/docs/workspace/raycasting','Hit results and filtering; original local-domain design separate', [3]),
]
receipts={'retrieval_date_utc':'2026-10-17','devforum_topics':sources,'official_api':[{'name':a,'url':u,'focused_read':d,'notes':n,'inspection':'Official source text read; not a native API test','derived_word_budget':200} for a,u,d,n in api], 'visual_inspections':[
 {'path':str(OLD/'References/Frames/rIXyQ4RAwws/0386.000.jpg'),'type':'one saved sampled frame','source_video_id':'rIXyQ4RAwws','sample_seconds':386,'observed':'Selected Beam between two blocks; broad pale band; visible Transparency 0.5 and LightEmission 0.','not_established':'Temporal sorting, full effect implementation, native local reproduction, continuous viewing'},
 {'path':str(OLD/'References/Frames/AdgzWAh_yw8/0190.000.jpg'),'type':'one saved sampled frame','source_video_id':'AdgzWAh_yw8','sample_seconds':190,'observed':'Circular bright ring over grid; ParticleEmitter under Part; Disc and Outward visible.','not_established':'Surface conformity, collision, temporal stability, performance, continuous viewing'}], 'copyright_policy':'Only brief paraphrased evidence anchors and short evaluation receipts; remaining protocols are original proposals. No copied creator code or verbatim quotations.'}
(ROOT/'Records/source-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def body_words(raw):
    raw=re.sub(r'^---\s*\n.*?\n---\s*\n','',raw,flags=re.S)
    raw=raw.split('\n## Related work\n')[0]
    raw=re.sub(r'^#+.*$','',raw,flags=re.M)
    raw=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',raw)
    raw=re.sub(r'https?://\S+','',raw)
    return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",raw))
rows=[]
for p in notes:
    raw=p.read_text(encoding='utf-8')
    rows.append({'path':p.relative_to(ROOT).as_posix(),'body_words':body_words(raw),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'source_urls':sorted(set(re.findall(r'https?://[^)\s]+',raw)))})
total=sum(r['body_words'] for r in rows)
index='''---
title: "Spatial Non-mesh VFX — production failure atlas"
date: 2026-10-17
tags: [index, vfx, non-mesh, research]
status: researched-proposals
implementation: false
---

# Spatial Non-mesh VFX — production failure atlas

Twelve focused extensions to the existing non-mesh recipes: view dependence, depth cues, surface topology, rotating supports, late arrival, transparent overlap, phase-preserving LOD, curved projectile frames, weather handoffs, editable AI authoring, ribbon sampling, and adversarial acceptance. These are original production proposals grounded in narrowly attributed source facts, not a tested game implementation.

Read the relevant source recipe and these failure tests together. The section preserves approved locomotion, Theme089/Inked Steel, the current roster, and the G-only stun/knockdown/control-denial rule. E-RIDE is excluded. No game edits, plugin installations, media downloads, or asset-pack imports occurred in this section.

## Study route

'''
for p,row in zip(notes,rows): index+=f"- {link(p.stem[3:],p)} — {row['body_words']:,} body words.\n"
index+=f'''
## Evidence and limits

The section contains {total:,} common body words, excluding YAML, headings, link URLs, and Related work lists. Eleven distinct DevForum topics were evaluated through original creator/staff text exposed in indexed results; this is more than metadata discovery, but not a claim that every reply was read. Direct topic opens sometimes returned a JavaScript challenge. Seven official API sources were read in focused sections. Two existing sampled editor stills were inspected. No continuous video playback, audio review, native rendering, installed-plugin operation, or device performance test was performed.

Each note distinguishes evidence from proposed construction and acceptance tests. Historical announcements remain historical; creator performance and tool claims remain unverified locally. The source receipts record the exact topics, authors, scope, and limitations. No source is used as permission to reproduce its art in production.

'''
index+='- '+link('Source and visual inspection receipts',ROOT/'Records/source-receipts.json')+'\n'
index+='- '+link('Section manifest',ROOT/'Records/manifest.json')+'\n'
index+='- '+link('Validation report',ROOT/'Records/validation.json')+'\n'
index+='- '+link('Existing non-mesh production research',OLD/'INDEX.md')+'\n'
index+='- '+link('Expansion 02 research',OLD/'Expansion 02/INDEX.md')+'\n'
index+='- '+link('Reference-first creation and visual acceptance',VAULT/'14 Studio Production/Workflows/Reference-first creation and visual acceptance.md')+'\n'
(ROOT/'INDEX.md').write_text(index,encoding='utf-8')
manifest={'section':'Spatial Non-mesh VFX','date':'2026-10-17','author_agent':'r6_anime_vfx_research','note_count':len(rows),'body_words':total,'minimum_note_words':min(x['body_words'] for x in rows),'count_method':'YAML/headings/URLs/Related work excluded; link labels and ordinary body prose counted','notes':rows,'distinct_devforum_topics_evaluated':len({s['topic_id'] for s in sources}),'official_api_sources':len(api),'saved_stills_inspected':2,'new_media_downloads':0,'continuous_playback':False,'audio_review':False,'native_tests':False,'live_changes':False,'plugin_installations':False,'evidence_receipts':'source-receipts.json','limitations':['Original proposals require isolated native implementation and visual review','Tool capabilities are documented claims, not installed-version verification','Native performance and deterministic particle replay are not established'],'generated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(ROOT/'Records/manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(ROOT/'Records/validation.json').write_text('{}\n',encoding='utf-8')
broken=[]; local=0; metadata=[]
for p in sorted(ROOT.glob('*.md')):
    raw=p.read_text(encoding='utf-8')
    if not raw.startswith('---\n') or 'implementation: false' not in raw.split('---',2)[1]: metadata.append(p.name)
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',raw):
        if target.startswith(('https:','http:','#')): continue
        local+=1
        dest=(p.parent/unquote(target.split('#')[0])).resolve()
        if not dest.exists(): broken.append({'from':p.name,'target':target})
validation={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'substantive_notes':len(rows),'all_notes_at_least_700_words':all(x['body_words']>=700 for x in rows),'minimum_body_words':min(x['body_words'] for x in rows),'total_body_words':total,'local_links_checked':local,'broken_links':broken,'metadata_failures':metadata,'devforum_topics':len(sources),'source_receipts_present':True,'new_media_downloads':0,'native_tests_performed':False}
(ROOT/'Records/validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(validation,indent=2))
print(json.dumps([{'name':r['path'],'words':r['body_words']} for r in rows],indent=2))
